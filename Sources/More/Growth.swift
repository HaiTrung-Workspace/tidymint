import SwiftUI
import AppKit
import IOKit.ps

// MARK: - What grew (Statistics)

/// The size of the big places on the startup disk, measured once a day and kept on this Mac, so the Statistics page can
/// answer "what grew this week". Only folder names and sizes are stored, in the app's own folder. Nothing is sent anywhere.
///
/// One pass over the home folder puts every file into a bucket: the top-level folder ("Documents", ".npm"), or, inside
/// Library, one level further ("Library/Logs") and two levels for the folders that hold one folder per app
/// ("Library/Application Support/Zalo"). A few places outside the home folder are added by name ("sys:" keys).
enum GrowthLog {
    typealias Day = [String: Int64]
    static var path: String { Stats.dir + "/folder-history.json" }
    static let keepDays = 35
    /// Smaller buckets are left out of the record, which keeps the file small.
    static let minBucket: Int64 = 20_000_000
    /// Growth below this is not worth a line.
    static let minGrowth: Int64 = 100_000_000
    static let perApp: Set<String> = ["Application Support", "Caches", "Containers", "Group Containers", "Developer"]

    private static let lock = NSLock()
    private static var busy = false
    private static var doneDay = ""   // the day this launch already has a record for
    private static var notBefore = Date.distantPast   // on battery: when to look again
    /// On battery the daily measurement waits for the charger, unless the newest record is this many days old.
    static let batteryWaitDays = 3

    /// True on a laptop that is running from its battery (a Mac without a battery is never "on battery").
    static var onBattery: Bool {
        guard let info = IOPSCopyPowerSourcesInfo()?.takeRetainedValue(),
              let type = IOPSGetProvidingPowerSourceType(info)?.takeUnretainedValue() as String? else { return false }
        return type == kIOPMBatteryPowerKey
    }
    /// No record yet, or the newest one is `batteryWaitDays` old or more.
    static func stale(_ all: [String: Day], today: String) -> Bool {
        guard let last = all.keys.max(), let a = DiskHistory.key.date(from: last), let b = DiskHistory.key.date(from: today) else { return true }
        return (Calendar.current.dateComponents([.day], from: a, to: b).day ?? 0) >= batteryWaitDays
    }
    static var isBusy: Bool { lock.lock(); defer { lock.unlock() }; return busy }

    static func load() -> [String: Day] {
        guard let d = FileManager.default.contents(atPath: path), let m = try? JSONDecoder().decode([String: Day].self, from: d) else { return [:] }
        return m
    }

    /// Called often (with the free-space reading). Measures at most once a day, off the main thread, at the lowest priority.
    /// `force` measures again and replaces today's record. A pass over the home folder takes a minute or two of one
    /// processor core, so on battery it waits (see `batteryWaitDays`); `force` measures either way.
    @MainActor static func recordIfDue(force: Bool = false, done: (@MainActor () -> Void)? = nil) {
        guard !Demo.active else { return }
        let day = DiskHistory.key.string(from: Date())
        lock.lock()
        if busy || (!force && (doneDay == day || Date() < notBefore)) { lock.unlock(); return }
        busy = true
        lock.unlock()
        let battery = !force && onBattery
        Task.detached(priority: .background) {
            var all = load()
            let wait = battery && all[day] == nil && !stale(all, today: day)
            if !wait && (force || all[day] == nil) {
                all[day] = measure()
                if all.count > keepDays { for k in all.keys.sorted().prefix(all.count - keepDays) { all.removeValue(forKey: k) } }
                _ = Stats.path   // makes the folder
                if let d = try? JSONEncoder().encode(all) { try? d.write(to: URL(fileURLWithPath: path), options: .atomic) }
            }
            finish(day, wait: wait)
            if let done { await MainActor.run { done() } }
        }
    }

    private static func finish(_ day: String, wait: Bool) {
        lock.lock(); busy = false
        if wait { notBefore = Date().addingTimeInterval(900) } else { doneDay = day }
        lock.unlock()
    }

    /// The bucket of an item `level` folders below the home folder, `names` being its first three path components.
    static func bucket(_ names: [String], level: Int, isDir: Bool) -> String {
        let n0 = names[0]
        if n0 != "Library" { return level == 1 && !isDir ? "~" : n0 }
        if level == 1 || (level == 2 && !isDir) { return "Library" }
        let n1 = names[1]
        if !perApp.contains(n1) || level == 2 || (level == 3 && !isDir) { return "Library/" + n1 }
        return "Library/" + n1 + "/" + names[2]
    }

    static func measure() -> Day {
        var out: Day = [:]
        let fm = FileManager.default
        let keys: [URLResourceKey] = [.totalFileAllocatedSizeKey, .fileAllocatedSizeKey, .isDirectoryKey]
        let keySet = Set(keys)
        var names = ["", "", ""]
        if let en = fm.enumerator(at: Scanner.home, includingPropertiesForKeys: keys, options: [], errorHandler: { u, e in Unread.note(u, e); return true }) {
            for case let f as URL in en {
                let level = en.level
                if level >= 1 && level <= 3 { names[level - 1] = f.lastPathComponent }
                guard let v = try? f.resourceValues(forKeys: keySet) else { continue }
                let s = Int64(v.totalFileAllocatedSize ?? v.fileAllocatedSize ?? 0)
                if s > 0 { out[bucket(names, level: level, isDir: v.isDirectory == true), default: 0] += s }
            }
        }
        // Outside the home folder: the places the System Data page explains, and the apps.
        out["sys:tmp"] = SysData.biggest(URL(fileURLWithPath: "/private/tmp")).total
        if let t = SysData.userTempDir() { out["sys:apptmp"] = SysData.biggest(t).total }
        out["sys:browserclones"] = SysData.browserClones().size
        var swap: Int64 = 0
        for dir in SysData.swapDirs() {
            for u in Scanner.children(dir, hidden: true) { swap += Int64((try? u.resourceValues(forKeys: [.totalFileAllocatedSizeKey]).totalFileAllocatedSize) ?? 0) }
        }
        out["sys:swap"] = swap
        out["sys:applications"] = Scanner.size(URL(fileURLWithPath: "/Applications"))
        return out.filter { $0.value >= minBucket }
    }

    struct Row: Identifiable { let key: String; let now: Int64; let delta: Int64; var id: String { key } }
    /// What grew by `minGrowth` or more between the oldest record of the last `days` days and the newest record.
    /// `from` and `to` are the two days compared; `from` is nil while there is only one record.
    static func grew(days: Int, in all: [String: Day]) -> (rows: [Row], from: Date?, to: Date?) {
        guard let last = all.keys.max(), let lastDate = DiskHistory.key.date(from: last), let now = all[last] else { return ([], nil, nil) }
        let floor = Calendar.current.date(byAdding: .day, value: -days, to: lastDate) ?? lastDate
        let floorKey = DiskHistory.key.string(from: floor)
        guard let first = all.keys.filter({ $0 < last && $0 >= floorKey }).min(), let base = all[first] else { return ([], nil, lastDate) }
        var rows: [Row] = []
        for (k, v) in now {
            let d = v - (base[k] ?? 0)
            if d >= minGrowth { rows.append(Row(key: k, now: v, delta: d)) }
        }
        return (rows.sorted { $0.delta > $1.delta }, DiskHistory.key.date(from: first), lastDate)
    }

    static func label(_ key: String) -> String {
        switch key {
        case "sys:tmp": return t("Shared temporary files", "File tạm chung")
        case "sys:apptmp": return t("Temporary files of apps", "File tạm của các app")
        case "sys:browserclones": return t("Browser temporary copies", "Bản sao tạm của trình duyệt")
        case "sys:swap": return t("Swap and sleep files", "Bộ nhớ ảo và file ngủ")
        case "sys:applications": return t("Apps (/Applications)", "Ứng dụng (/Applications)")
        case "~": return t("Files right in your home folder", "File nằm ngay trong thư mục nhà")
        default: return "~/" + key
        }
    }
}

final class GrowPick: ObservableObject { @Published var days = 7 }

/// Under the free-space chart: the folders that grew most over 1, 7 or 30 days.
struct GrowthCard: View {
    @StateObject private var pick = GrowPick()
    @StateObject private var tick = Flag()
    var body: some View {
        let all = GrowthLog.load()
        let r = GrowthLog.grew(days: pick.days, in: all)
        let busy = GrowthLog.isBusy
        let dm: DateFormatter = { let f = DateFormatter(); f.dateFormat = "dd/MM"; return f }()
        let since: String? = r.from.map { a in
            var s = t("since ", "so với ") + dm.string(from: a)
            if let b = r.to, !Calendar.current.isDateInToday(b) { s += t(", measured ", ", đo ngày ") + dm.string(from: b) }
            return s
        }
        VStack(alignment: .leading, spacing: 8) {
            HStack(spacing: 10) {
                Text(t("What grew", "Cái gì tăng")).font(.system(size: fs(12), weight: .semibold)).foregroundColor(Theme.sub)
                if let s = since { Text(s).font(.system(size: fs(11))).foregroundColor(Theme.sub) }
                Spacer()
                if busy {
                    Text(t("Measuring...", "Đang đo...")).font(.system(size: fs(11))).foregroundColor(Theme.sub)
                } else {
                    TextLink(t("Measure now", "Đo lại"), size: fs(11)) {
                        GrowthLog.recordIfDue(force: true) { tick.v.toggle() }
                        tick.v.toggle()
                    }
                }
                Picker("", selection: $pick.days) {
                    Text(t("1 day", "1 ngày")).tag(1); Text(t("7 days", "7 ngày")).tag(7); Text(t("30 days", "30 ngày")).tag(30)
                }.pickerStyle(.segmented).controlSize(.small).fixedSize()
            }
            if r.from == nil {
                Text(t("Not enough days yet. Tidymint notes the size of the big folders once a day while it is open.",
                       "Chưa đủ số ngày. Tidymint ghi dung lượng các thư mục lớn mỗi ngày một lần khi app đang mở."))
                    .font(.system(size: fs(12))).foregroundColor(Theme.sub).fixedSize(horizontal: false, vertical: true).padding(.vertical, 6)
            } else if r.rows.isEmpty {
                Text(t("Nothing grew by 100 MB or more.", "Không có gì tăng từ 100 MB trở lên."))
                    .font(.system(size: fs(12))).foregroundColor(Theme.sub).padding(.vertical, 6)
            } else {
                VStack(spacing: 0) {
                    ForEach(r.rows.prefix(5)) { row in
                        HStack(spacing: 10) {
                            Text(GrowthLog.label(row.key)).font(.system(size: fs(12))).foregroundColor(Theme.text).lineLimit(1).truncationMode(.middle)
                            Spacer(minLength: 8)
                            Text(t("now ", "nay ") + fmt(row.now)).font(.system(size: fs(11)).monospacedDigit()).foregroundColor(Theme.sub)
                            Text("+" + fmt(row.delta)).font(.system(size: fs(12), weight: .semibold).monospacedDigit()).foregroundColor(Theme.text)
                                .frame(minWidth: 76, alignment: .trailing)
                        }.padding(.vertical, 4)
                    }
                }
                if r.rows.count > 5 {
                    Text(t("and \(r.rows.count - 5) more", "và \(r.rows.count - 5) mục nữa")).font(.system(size: fs(11))).foregroundColor(Theme.sub)
                }
            }
        }.padding(14).background(RoundedRectangle(cornerRadius: 12, style: .continuous).fill(Theme.card))
    }
}
