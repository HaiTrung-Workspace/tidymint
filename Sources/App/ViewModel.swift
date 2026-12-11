import SwiftUI
import AppKit
import UserNotifications
import ServiceManagement
import CryptoKit
import QuickLookThumbnailing
import QuickLook
import Vision
import PDFKit
import Charts
import ImageIO
import AVFoundation

// MARK: - ViewModel

enum Page: String, CaseIterable, Identifiable {
    case smart = "Smart Scan", cleanup = "Cleanup", byapp = "Clean by App", large = "Large & Old Files", lens = "Space Lens", trash = "Trash", ignore = "Ignore List", cloud = "Cloud Cleanup", settings = "Settings", apps = "Uninstaller", dupes = "Duplicates", startup = "Startup", stats = "Stats", contact = "Contact"
    #if TIDYMINT_PRIVATE
    case menubar = "Mintbar", windows = "Mintangle", shelf = "Mintdrop"
    #endif
    var id: String { rawValue }
    /// ⌘ plus this key opens the page from the main window: 1 to 4 for the cleaning pages, 5 to 8 for the tools (fixed
    /// per tool, so a build without one leaves its digit unused), and the comma every Mac app uses for Settings. Letters
    /// were tried first and clashed with system-wide shortcuts (⌘D, ⌘B) on the first Mac they ran on.
    var shortcutKey: String? {
        switch self {
        case .smart: return "1"
        case .byapp: return "2"
        case .apps: return "3"
        case .trash: return "4"
        #if TIDYMINT_PRIVATE
        case .windows: return featureMintangle ? "5" : nil
        case .shelf: return featureShelf ? "6" : nil
        #endif
        case .settings: return ","
        default:
            #if TIDYMINT_PRIVATE
            if self == .menubar { return "7" }
            #endif
            return nil
        }
    }
    var label: String {
        switch self {
        case .smart: return t("Clean Now", "Dọn ngay")
        case .cleanup: return t("Cleanup Details", "Dọn rác chi tiết")
        case .byapp: return t("Clean by App", "Dọn theo ứng dụng")
        case .large: return t("Large Files", "File lớn")
        case .lens: return t("Space Lens", "Bản đồ ổ đĩa")
        case .trash: return t("Trash", "Thùng rác")
        case .ignore: return t("Ignore List", "Bỏ qua")
        case .cloud: return t("Cloud", "Đám mây")
        case .settings: return t("Settings", "Cài đặt")
        case .apps: return t("Uninstaller", "Gỡ app")
        case .dupes: return t("Duplicates", "File trùng")
        case .startup: return t("Startup Items", "Khởi động cùng máy")
        case .stats: return t("Statistics", "Thống kê")
        case .contact: return t("Contact", "Liên hệ")
        #if TIDYMINT_PRIVATE
        case .windows: return "Mintangle"
        case .shelf: return "Mintdrop"
        case .menubar: return "Mintbar"
        #endif
        }
    }
    var icon: String {
        switch self {
        case .smart: return "sparkles"
        case .cleanup: return "trash.slash"
        case .byapp: return "square.grid.2x2"
        case .large: return "scalemass"
        case .lens: return "chart.pie"
        case .trash: return "trash"
        case .ignore: return "eye.slash"
        case .cloud: return "icloud"
        case .settings: return "gearshape"
        case .apps: return "shippingbox"
        case .dupes: return "square.on.square"
        case .startup: return "power"
        case .stats: return "chart.bar"
        case .contact: return "envelope"
        #if TIDYMINT_PRIVATE
        case .windows: return "rectangle.lefthalf.inset.filled"
        case .shelf: return "tray"
        case .menubar: return "ellipsis.rectangle"
        #endif
        }
    }
}

enum Phase { case idle, scanning, summary, review, done }

@MainActor final class VM: ObservableObject {
    @Published var page: Page = .smart {
        didSet {
            if VM.advancedPages.contains(page), !advancedOpen { advancedOpen = true }
            fresh.remove(page)
            hoverFile = nil; fileQL = nil   // a row of the old page may never report the pointer leaving
            if page == .settings { seenVersion = newVersion }
            if page != oldValue { Usage.opened(String(describing: page)) }
        }
    }
    /// Sidebar badges: pages whose scan finished while another page was open, until they are opened.
    @Published var fresh = Set<Page>()
    @Published var seenVersion: String? = nil
    func markDone(_ p: Page) { if page != p { fresh.insert(p) }; Usage.scanned(String(describing: p)) }
    func isBusy(_ p: Page) -> Bool {
        switch p {
        case .smart, .cleanup: return phase == .scanning
        case .large: return largePhase == .scanning
        case .dupes: return dupBusy
        case .lens: return lensBusy
        case .cloud: return cloudBusy
        case .byapp: return appBusy
        case .apps: return appsBusy
        case .startup: return launchBusy
        default: return false
        }
    }
    var hasUnseenUpdate: Bool { newVersion != nil && seenVersion != newVersion && page != .settings }
    /// Things waiting in Settings: a new version not seen yet, Full Disk Access still off. Shown as a number on the Settings row.
    var settingsPending: Int { (hasUnseenUpdate ? 1 : 0) + (fullDiskAccess ? 0 : 1) }
    @Published var phase: Phase = .idle
    @Published var cats: [Category] = []
    @Published var large: [CleanItem] = []
    @Published var largePhase: Phase = .idle
    @Published var trashSize: Int64 = 0
    @Published var trashCount = 0
    /// What is in the Trash on each external drive (name, items, size); the Mac's own Trash is the rest.
    @Published var trashOnDrives: [(String, Int, Int64)] = []
    /// Set after Empty Trash when something stayed behind, so the page can say so instead of looking stuck.
    @Published var trashLeftNote: String? = nil
    @Published var freeGB: Double = 0
    @Published var totalGB: Double = 0
    @Published var lastResult = ""
    @Published var ignored: [String] = IgnoreList.paths
    // Space Lens
    @Published var lensPath: [URL] = []
    @Published var lensNodes: [Node] = []
    @Published var lensBusy = false
    @Published var hoverNode: UUID? = nil
    @Published var lang: String = appLang
    static let advancedPages: Set<Page> = [.large, .dupes, .lens, .cloud, .startup, .stats, .ignore]
    /// Folded on every launch so the first screen stays simple; opens when the user asks or an advanced page is shown.
    @Published var advancedOpen: Bool = false
    func setAdvanced(_ on: Bool) { advancedOpen = on }

    /// The refused folders are named in the language of the last access check: look again so they follow at once.
    func setLang(_ l: String) { appLang = l; UserDefaults.standard.set(l, forKey: "lang"); lang = l; checkFullDiskAccess() }
    @Published var textSize: String = appTextSize
    func setTextSize(_ v: String) {
        let old = uiScale
        appTextSize = v; UserDefaults.standard.set(v, forKey: "textSize"); textSize = v
        theme = appTheme   // the root view is keyed on this; re-assigning rebuilds every view with the new sizes
        fitWindow(from: old)
    }
    /// After a text-size change, grow or shrink the main window by the same ratio, so the layout keeps its proportions
    /// instead of leaving empty space (Small) or squeezing (Large). Top-left corner stays put; never larger than the screen.
    /// Like System Settings: the window widens only up to a set width (sidebar + a ~950 pt content area, scaled with the
    /// text size), so content never floats in wide empty margins. Set on the NSWindow directly: a SwiftUI max frame with
    /// content-size resizability made the scene update loop and crash (04/11/2026).
    static var maxWindowWidth: CGFloat { (120 + 140 * uiScale) + 950 * uiScale }
    func applyWindowLimits() {
        guard let w = mainWindow else { return }
        // SwiftUI rewrites contentMaxSize on every layout, so set the frame limit (maxSize) too, and clamp after any
        // resize as a last guard (e.g. a resize that does not go through the size limits).
        w.maxSize = NSSize(width: VM.maxWindowWidth, height: CGFloat.greatestFiniteMagnitude)
        w.contentMaxSize = NSSize(width: VM.maxWindowWidth, height: CGFloat.greatestFiniteMagnitude)
        clampWindow(w)
        if resizeObs == nil {
            resizeObs = NotificationCenter.default.addObserver(forName: NSWindow.didResizeNotification, object: w, queue: .main) { [weak self] n in
                MainActor.assumeIsolated { if let w = n.object as? NSWindow { self?.clampWindow(w) } }
            }
        }
    }
    private var resizeObs: NSObjectProtocol?
    func clampWindow(_ w: NSWindow) {
        guard w.frame.width > VM.maxWindowWidth + 1 else { return }
        var f = w.frame; f.size.width = VM.maxWindowWidth; w.setFrame(f, display: true)
    }
    /// The main window, handed over by WindowGrabber (SwiftUI's window has no stable title or identifier to search by).
    weak var mainWindow: NSWindow?
    func fitWindow(from old: CGFloat) {
        applyWindowLimits()
        guard let w = mainWindow, old > 0 else { return }
        let r = uiScale / old
        guard abs(r - 1) > 0.01 else { return }
        let vf = (w.screen ?? NSScreen.main)?.visibleFrame ?? w.frame
        var f = w.frame
        let top = f.maxY
        f.size.width = min(vf.width, VM.maxWindowWidth, max(980 * uiScale, f.width * r))
        f.size.height = min(vf.height, max(600, f.height * r))
        f.origin.y = max(vf.minY, top - f.height)
        f.origin.x = min(max(vf.minX, f.origin.x), vf.maxX - f.width)
        w.setFrame(f, display: true, animate: true)
    }
    @Published var theme: String = appTheme
    func setTheme(_ id: String) {
        appTheme = id; UserDefaults.standard.set(id, forKey: "theme"); theme = id
        NSApp.applicationIconImage = dockIcon(Theme.p)
    }
    @Published var projects: [String] = Prefs.projectFolders
    func addProjectFolder() {
        let p = NSOpenPanel(); p.canChooseDirectories = true; p.canChooseFiles = false; p.allowsMultipleSelection = true
        p.prompt = t("Add", "Thêm")
        guard p.runModal() == .OK else { return }
        var list = Prefs.projectFolders
        for u in p.urls { Prefs.rememberVolume(of: u.path); let q = Prefs.canonical(u.path); if !list.contains(q) { list.append(q) } }
        Prefs.projectFolders = list; projects = list
    }
    func removeProjectFolder(_ path: String) { Prefs.projectFolders.removeAll { $0 == path }; projects = Prefs.projectFolders }
    @Published var extras: [String] = Prefs.extraFolders
    /// Extra folders whose drive is not plugged in right now; refreshed when the list changes and when Settings opens.
    @Published var extrasMissing = Set<String>()
    func refreshExtras() { extrasMissing = Set(Prefs.extraFolders.filter { Prefs.resolveExtra($0) == nil }) }
    func addExtraFolder() {
        let p = NSOpenPanel(); p.canChooseDirectories = true; p.canChooseFiles = false; p.allowsMultipleSelection = true
        p.directoryURL = URL(fileURLWithPath: "/Volumes"); p.prompt = t("Add", "Thêm")
        guard p.runModal() == .OK else { return }
        var list = Prefs.extraFolders
        var ids = Prefs.extraVolumeIDs
        var refused: [Prefs.ExtraCheck] = []
        for u in p.urls {
            let c = Prefs.extraCheck(u)
            guard c == .ok else { refused.append(c); continue }
            let path = u.resolvingSymlinksInPath().path
            if !list.contains(path) { list.append(path) }
            if Prefs.onOtherDrive(path), let id = (try? u.resourceValues(forKeys: [.volumeUUIDStringKey]))?.volumeUUIDString { ids[path] = id; Prefs.rememberVolume(of: path) }
        }
        Prefs.extraVolumeIDs = ids; Prefs.extraFolders = list; extras = list; refreshExtras()
        if let c = refused.first {
            let a = NSAlert()
            switch c {
            case .network:
                a.messageText = t("Network drives are not supported", "Chưa hỗ trợ ổ mạng")
                a.informativeText = t("macOS has no Trash on a network drive.", "macOS không có Thùng rác trên ổ mạng.")
            case .readOnly:
                a.messageText = t("This drive is read-only", "Ổ này chỉ đọc")
                a.informativeText = t("Files on it cannot be moved to the Trash (common for NTFS drives formatted on Windows).", "Không chuyển được file trên ổ này vào Thùng rác (hay gặp với ổ NTFS định dạng trên Windows).")
            case .timeMachine:
                a.messageText = t("This is a Time Machine backup", "Đây là ổ sao lưu Time Machine")
                a.informativeText = t("Remove old backups in Time Machine.", "Xoá bản sao lưu cũ trong Time Machine.")
            default:
                a.messageText = t("Pick an external drive or a folder in your home folder", "Chọn một ổ ngoài hoặc một thư mục trong thư mục người dùng")
                a.informativeText = t("Library, system folders and the whole startup disk are not scanned.", "Không quét Library, thư mục hệ thống hay cả ổ khởi động.")
            }
            a.runModal()
        }
    }
    func removeExtraFolder(_ path: String) {
        Prefs.extraFolders.removeAll { $0 == path }; Prefs.extraVolumeIDs[path] = nil; extras = Prefs.extraFolders; refreshExtras()
    }
    @Published var crossKeep: String = Prefs.crossKeep
    func setCrossKeep(_ v: String) { Prefs.crossKeep = v; crossKeep = v }

    // Monitor (menu bar)
    @Published var ramUsed: Double = 0
    @Published var ramTotal: Double = 0
    @Published var lowSpaceGB: Double = UserDefaults.standard.object(forKey: "lowSpaceGB") as? Double ?? 30
    @Published var ramAlert: Bool = UserDefaults.standard.object(forKey: "ramAlert") as? Bool ?? true
    /// Daily check for a new version (asked for on MacRumors, 04/11/2026). Off: no automatic check; "Check Now" still works.
    @Published var openAtLogin: Bool = SMAppService.mainApp.status == .enabled
    var lastDiskAlert = Date.distantPast, lastRamAlert = Date.distantPast
    var timer: Timer?

    // Applications
    @Published var apps: [AppEntry] = []
    @Published var appsBusy = false
    @Published var selApp: UUID? = nil
    @Published var appsTab = 0            // 0 apps, 1 leftovers, 2 installers
    @Published var leftovers: [CleanItem] = []
    @Published var installers: [CleanItem] = []
    @Published var appsMsg = ""
    @Published var appsMsgErr = false
    /// App whose related files are still being searched: Uninstall waits, so the app is not removed without its data.
    @Published var relatedLoading: UUID? = nil
    /// Apps dragged to the Trash in Finder left these behind (optional hint, see TrashHint). Newest first, a few at most.
    @Published var trashHints: [TrashHintInfo] = []
    /// Shown in place of a card when a clicked notification has nothing left to offer.
    @Published var trashHintNote = ""
    /// Cards whose full list is open.
    @Published var trashHintOpen = Set<String>()
    @Published var trashHintOn: Bool = UserDefaults.standard.bool(forKey: "trashHint")

    // Duplicates
    @Published var dupes: [DupGroup] = []
    /// The Duplicates list as it was right before the last clean there, kept with that clean's Undo date, so Undo can
    /// put the copies that come back into their groups again (the list stayed empty after Undo, found 01/12/2026).
    /// `moved`: the paths that clean moved to the Trash.
    var dupUndo: (date: Date, groups: [DupGroup], moved: Set<String>)? = nil
    @Published var dupBusy = false
    @Published var dupCount = 0
    @Published var dupMsg = ""
    var dupWasted: Int64 { dupes.reduce(0) { $0 + $1.wasted } }
    var dupSelected: Int64 { dupes.reduce(0) { $0 + $1.selectedSize } }
    @Published var refsBusy = false

    // Startup items (LaunchAgents / LaunchDaemons)
    @Published var launch: [LaunchEntry] = []
    @Published var launchMsg = ""
    @Published var launchBusy = false
    var launchAttention: Int { launch.filter(\.attention).count }

    // Cloud
    @Published var clouds: [CloudProvider] = []
    @Published var cloudBusy = false
    @Published var cloudMsg = ""

    init() {
        SettingsBackup.applyPending()   // history from a just-loaded backup, merged before anything reads the data folder
        if UserDefaults.standard.bool(forKey: SettingsBackup.permCheckKey) { page = .settings }   // permissions to grant again
        refreshDisk(); refreshTrash(); refreshRAM()
        UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound]) { _, _ in }
        timer = Timer.scheduledTimer(withTimeInterval: 10, repeats: true) { [weak self] _ in
            Task { @MainActor in self?.tick() }
        }
        // Memory alert: macOS's own memory pressure, the yardstick of Activity Monitor (and of the Memory widget). A Mac
        // with over 90% of its RAM in use is often fine (macOS keeps recent files in RAM), so "90% used" warned while
        // nothing was wrong (20/11/2026).
        let src = DispatchSource.makeMemoryPressureSource(eventMask: [.critical], queue: .main)
        src.setEventHandler { [weak self] in MainActor.assumeIsolated { self?.memoryCritical() } }
        src.activate(); pressureSource = src
    }
    private var pressureSource: DispatchSourceMemoryPressure?
    func memoryCritical() {
        guard ramAlert, Date().timeIntervalSince(lastRamAlert) > 3600 else { return }
        lastRamAlert = Date(); refreshRAM()
        notify(t("Memory is running low", "Mac đang thiếu bộ nhớ"),
               String(format: t("macOS is short of memory (%.1f of %.0f GB in use). Quit apps you are not using.",
                                "macOS đang thiếu bộ nhớ (dùng %.1f / %.0f GB). Tắt bớt app không dùng."), ramUsed, ramTotal))
    }

    /// Assign only on a visible change: every assignment of a published value redraws every open page.
    func refreshRAM() {
        let r = ramInfo()
        if abs(r.used - ramUsed) >= 0.05 { ramUsed = r.used }
        if r.total != ramTotal { ramTotal = r.total }
    }
    var tickCount = 0
    func tick() {
        refreshRAM(); tickCount += 1
        if tickCount % 6 == 0 { refreshDisk() }
        if tickCount % 360 == 30 { checkUpdates(source: "b") }   // once an hour while the app runs; the check itself is once a day
        if lowSpaceGB > 0 && freeGB > 0 && freeGB < lowSpaceGB && Date().timeIntervalSince(lastDiskAlert) > 6 * 3600 {
            lastDiskAlert = Date()
            notify(t("Low disk space", "Ổ sắp đầy"),
                   String(format: t("Only %.0f GB left. Open Tidymint to free up space.", "Chỉ còn %.0f GB. Mở Tidymint để dọn."), freeGB))
        }
    }
    func notify(_ title: String, _ body: String) {
        let c = UNMutableNotificationContent(); c.title = title; c.body = body; c.sound = .default
        UNUserNotificationCenter.current().add(UNNotificationRequest(identifier: UUID().uuidString, content: c, trigger: nil))
    }
    /// 0 fine, 1 getting low (under 1.25x the warning level), 2 low (under the warning level). 0 when the warning is off.
    var diskLevel: Int {
        guard freeGB > 0, lowSpaceGB > 0 else { return 0 }
        return freeGB < lowSpaceGB ? 2 : (freeGB < lowSpaceGB * 1.25 ? 1 : 0)
    }
    func setLowSpace(_ v: Double) { lowSpaceGB = v; UserDefaults.standard.set(v, forKey: "lowSpaceGB") }
    func setRamAlert(_ v: Bool) { ramAlert = v; UserDefaults.standard.set(v, forKey: "ramAlert") }
    func setOpenAtLogin(_ v: Bool) {
        do { if v { try SMAppService.mainApp.register() } else { try SMAppService.mainApp.unregister() } } catch { }
        openAtLogin = SMAppService.mainApp.status == .enabled
    }

    var junkTotal: Int64 { cats.reduce(0) { $0 + $1.total } }
    var junkSelected: Int64 { cats.reduce(0) { $0 + $1.selectedSize } }
    var largeSelected: Int64 { large.filter(\.selected).reduce(0) { $0 + $1.size } }

    func refreshDisk() {
        let v = try? URL(fileURLWithPath: NSHomeDirectory()).resourceValues(forKeys: [.volumeAvailableCapacityForImportantUsageKey, .volumeTotalCapacityKey])
        let f = Double(v?.volumeAvailableCapacityForImportantUsage ?? 0) / 1_000_000_000
        let tot = Double(v?.volumeTotalCapacity ?? 0) / 1_000_000_000
        if abs(f - freeGB) >= 0.05 { freeGB = f }
        if abs(tot - totalGB) >= 0.05 { totalGB = tot }
        if freeGB > 0 { DiskHistory.record(freeGB) }
        GrowthLog.recordIfDue()   // the sizes of the big folders, once a day, in the background
    }

    var trashGen = 0   // used by refreshTrash (Trash.swift)

    @Published var lastFreed: Int64 = 0
    @Published var lastCount = 0
    /// The Undo date of the clean `lastFreed` reports, so Undo of that clean can take it back (Trash.swift `undoLast`).
    var lastFreedSession: Date? = nil
    struct DoneInfo { let page: Page; let count: Int; let size: Int64; let fail: Int; var session: Date? = nil }
    @Published var doneInfo: DoneInfo? = nil
    /// What the last Undo put back, shown on the page it was started from (and on the Trash page) until the next clean.
    @Published var undoNote: (page: Page, text: String)? = nil
    func finished(_ p: Page, _ count: Int, _ size: Int64, _ fail: Int) {
        undoNote = nil; doneInfo = count > 0 ? DoneInfo(page: p, count: count, size: size, fail: fail, session: undoable?.date) : nil
        // One clean for the usage counts. The Uninstaller counts its own (an uninstall is not a clean, its leftovers are).
        if count > 0, p != .apps { Usage.cleaned(String(describing: p)) }
    }
    /// Set when Undo put back everything of the clean `lastFreed` reports; a new clean clears it.
    @Published var lastFreedUndone = false
    /// The step Clean Now shows (`SmartView`): its start once that clean is undone. Junk Details keeps `phase` (its Done
    /// page says "All done!" and what came back).
    var smartPhase: Phase { phase == .done && lastFreedUndone ? .idle : phase }
    /// The banner's Undo only belongs to the clean it reports: a later clean elsewhere replaces the Undo journal.
    var bannerCanUndo: Bool { guard let d = doneInfo, let u = undoable else { return false }; return d.session == nil || d.session == u.date }
    /// Undo from a list page: put the files back, then measure that page again so the list shows them.
    func undoFromBanner() {
        guard let d = doneInfo else { return }
        let before = undoable
        // Duplicates keeps its list from before the clean (dupUndo): Undo rebuilds the groups at once with the ticks as
        // they were, so no new scan (a full scan left the page empty for about 45 s and ticked every extra copy again).
        let dupKept = d.page == .dupes && before != nil && dupUndo?.date == before?.date
        undoLast()
        // Nothing came back (cancelled, or every move failed): the banner and its Undo stay as they are.
        guard let before, undoable?.entries.count != before.entries.count else { return }
        doneInfo = nil
        switch d.page {
        case .large: scanLarge()
        case .dupes: if !dupKept { scanDupes() }
        case .apps: scanApps()
        case .byapp: scanByApp()
        case .lens: if sysOpen { scanSys() } else { rescanLens() }
        default: break
        }
    }
    // Scan steps shown while scanning (Clean Now / Cleanup)
    @Published var scanStep = 0
    @Published var scanDetail = ""
    static var junkSteps: [String] { [t("User caches", "Bộ nhớ đệm người dùng"), t("App caches", "Bộ nhớ đệm trong app"), t("Logs", "Nhật ký"),
                                      t("Developer tools", "Công cụ lập trình"), t("Project drafts", "Nháp dự án"), t("Old downloads", "Downloads cũ")] }
    nonisolated func stepCallback() -> (Int, String) -> Void {
        { i, d in DispatchQueue.main.async { self.scanStep = i; self.scanDetail = d } }
    }
    // System Data explainer (a view inside Space Lens)
    @Published var sysOpen = false
    @Published var sysBusy = false
    @Published var sysParts: [SysPart] = []
    @Published var sysPurgeable: Int64 = 0
    // Space Lens selection and history
    @Published var lensSel = Set<URL>()
    @Published var lensFwd: [URL] = []
    var lensSelSize: Int64 { lensNodes.filter { lensSel.contains($0.url) }.reduce(0) { $0 + $1.size } }
    // Uninstaller filters
    /// Uninstaller: filter the app list by name (matches ignoring case and accents), on top of appsFilter.
    @Published var appsQuery = ""
    @Published var appsFilter = 0   // 0 all, 1 not opened in 6 months, 2 over 500 MB, 3 App Store, 4 other sources
    /// Remembered between launches (asked for on MacRumors, 04/11/2026).
    @Published var appsSort = min(max(UserDefaults.standard.integer(forKey: "appsSort"), 0), 2) {   // 0 size, 1 name, 2 last opened
        didSet { UserDefaults.standard.set(appsSort, forKey: "appsSort") }
    }

    var lastOK = Set<URL>()
    var lastErr = ""
    /// The items the last `trash` run could not move, by reason (`VM.refusalReason`, plus refused_safe), for the self-test.
    var lastRefusedBy: [String: Int] = [:]
    /// Where the first refusal of the last `trash` run happened (the bracket of its log line), for the self-test.
    var lastErrDetail = ""
    @Published var undoable: Journal.Session? = Journal.load()
    var failNote: String { lastErr.isEmpty ? "" : t(" Reason: ", " Lý do: ") + lastErr }

    // Clean by app
    @Published var appReports: [AppReport] = []
    @Published var appBusy = false
    @Published var appScanned = false
    @Published var appSel: String? = nil
    @Published var appMsg = ""
    @Published var appAge = 0      // months; 0 = no age filter applied
    /// Month viewer: the by-month row being looked at (nil = closed), its photos/videos/files newest first,
    /// companion files that are not media (Zalo's .rescache indexes), the focused file, the files ticked here, Quick Look.
    @Published var monthRef: MonthRef? = nil
    @Published var monthItems: [MonthItem] = []
    @Published var monthExtras: [URL] = []
    @Published var monthExtrasSize: Int64 = 0
    @Published var monthPick = Set<String>()
    @Published var monthFocus: String? = nil
    @Published var monthLoading = false
    @Published var monthCollapsed = Set<Int>()   // weeks folded in the month viewer
    var monthAnchor: String? = nil               // last file clicked, for Shift-click ranges
    @Published var qlURL: URL? = nil
    /// File lists (Large Files, Duplicates, leftovers...): Quick Look of one file (click, or Space over a row).
    @Published var fileQL: URL? = nil
    /// The file row under the pointer, for Space. Not published: only read when Space is pressed.
    var hoverFile: URL? = nil

    // Full Disk Access. Without it macOS hides Mail, Safari, Messages and similar folders from the scan,
    // silently, so the numbers look smaller than they are. Checked at launch and whenever the app comes back
    // to the front (the user usually returns straight from System Settings).
    // True only when every protected folder asked for opens (`DiskAccess`). With part of them (macOS 27.3 and later)
    // it stays false: the reminder stays, the Photos and Music libraries stay out, and the usage report says "off".
    @Published var fullDiskAccess = true
    @Published var diskAccess = DiskAccess.Level.full
    /// The protected folders macOS refused at the last look, by the name shown to the person.
    @Published var refusedFolders: [String] = []
    /// Folders macOS refused to open during the last Smart Scan (`Unread`).
    @Published var scanUnread = 0
    /// macOS refused to list ~/.Trash at the last look: its size is unknown, not zero.
    @Published var trashUnreadable = false
    func checkFullDiskAccess() {
        let r = DiskAccess.check()
        let names = r.refused.map { t(DiskAccess.probes[$0].en, DiskAccess.probes[$0].vi) }
        // Runs every time the app comes to the front: publish only a real change, so nothing is redrawn for nothing.
        if diskAccess != r.level { diskAccess = r.level }
        if refusedFolders != names { refusedFolders = names }
        if fullDiskAccess != (r.level == .full) { fullDiskAccess = r.level == .full }
        Usage.fullDisk = fullDiskAccess
        Scanner.limited = !fullDiskAccess
    }
    /// The reminder on the Smart Scan page; nil when every protected folder opens.
    var accessWarning: String? {
        switch diskAccess {
        case .full: return nil
        case .none:
            return t("Full Disk Access is off, so Mail, Safari, Messages and the Photos and Music libraries stay hidden from the scan. Turn on Tidymint in System Settings, then come back.",
                     "Chưa có quyền Truy cập toàn bộ ổ đĩa, nên Mail, Safari, Tin nhắn và thư viện Ảnh, Nhạc bị ẩn khỏi lượt quét. Bật Tidymint trong Cài đặt hệ thống rồi quay lại.")
        case .partial:
            let list = refusedFolders.joined(separator: ", ")
            return t("macOS lets Tidymint read only some protected folders. Left out of the scan: \(list), and the Photos and Music libraries. Allow them in System Settings, then come back.",
                     "macOS mới cho Tidymint đọc một phần thư mục được bảo vệ. Lượt quét đang bỏ qua: \(list), và thư viện Ảnh, Nhạc. Cho phép thêm trong Cài đặt hệ thống rồi quay lại.")
        }
    }
    /// The same state in a few words, under the Full Disk Access row in Settings; empty when all is readable.
    var accessShort: String {
        switch diskAccess {
        case .full: return ""
        case .none: return t("Off: Mail, Safari and Messages are left out of scans.", "Đang tắt: Mail, Safari, Tin nhắn bị bỏ qua khi quét.")
        case .partial:
            let list = refusedFolders.joined(separator: ", ")
            return t("Partly on. Left out of scans: \(list).", "Mới bật một phần. Bị bỏ qua khi quét: \(list).")
        }
    }
    /// Said in place of "nothing safe to clean" when the scan could not open every folder, so a Mac that was not
    /// read is never called tidy. nil when nothing was refused.
    var unreadNote: String? {
        // With every protected folder readable the count is not shown: whether macOS keeps some folders shut for
        // every app was not measured (research/official-sources/macos-full-disk-access.md, section 5).
        unreadLine(scanUnread)
    }
    var tidyTitle: String { unreadNote == nil ? t("Already tidy", "Máy đang gọn rồi") : t("Nothing found so far", "Chưa thấy gì để dọn") }
    /// The line under the Trash size on the Trash page.
    var trashLine: String {
        if trashUnreadable && trashCount == 0 {
            return t("macOS has not let Tidymint read the Trash. Allow it in System Settings > Privacy & Security > Full Disk Access.",
                     "macOS chưa cho Tidymint đọc Thùng rác. Cho phép trong Cài đặt hệ thống > Quyền riêng tư & Bảo mật > Truy cập toàn bộ ổ đĩa.")
        }
        return trashCount == 0 ? t("The Trash is empty.", "Thùng rác trống.") : t("\(plural(trashCount, "item")) in the Trash", "\(trashCount) mục trong Thùng rác")
    }
    /// The Trash size wherever it is shown (Home card, Trash page, menu bar, Stats): a Trash macOS refuses to list
    /// is "Not read", never "0 KB".
    var trashShown: String { trashUnreadable && trashCount == 0 ? t("Not read", "Chưa đọc được") : fmt(trashSize) }
    /// Folders macOS refused during the last scan of each page (Clean by App, Large Files, Duplicates, Uninstaller, Cloud,
    /// Space Lens: the folder on screen). Smart Scan keeps its own `scanUnread`.
    @Published var unreadBy: [Page: Int] = [:]
    /// Folders refused while the related files of one app were looked for (Uninstaller detail).
    @Published var relatedUnread: [UUID: Int] = [:]
    /// The line a page shows under its title for `n` refused folders; nil while access is full or nothing was refused.
    /// Same rule and words as Smart Scan (`unreadNote`): only while access is not full.
    func unreadLine(_ n: Int?) -> String? {
        guard !fullDiskAccess, let n, n > 0 else { return nil }
        // Wording through context/27 (08/12/2026): what happened, then what it means for the list; the button says how.
        return t("macOS did not let Tidymint read \(plural(n, "folder")), so some results may be missing.",
                 "macOS chưa cho Tidymint đọc \(n) thư mục, nên kết quả có thể còn thiếu.")
    }
    func unreadLine(_ p: Page) -> String? { unreadLine(unreadBy[p]) }

    // Updates
    @Published var newVersion: String? = nil
    /// Result line of the last manual "Check Now" when nothing newer was found (nil: show the usual hint).
    @Published var updResult: String? = nil
    @Published var updChecking = false
    func checkUpdates(force: Bool = false, source: String = "w") {
        guard force || !updChecking else { return }
        updChecking = true; if force { updResult = nil }
        let started = Date()
        Updates.check(force: force, source: source) { v in
            self.newVersion = v ?? Updater.shared.testVersion; self.updChecking = false
            Updater.shared.found(v)   // the manifest, and the background download when updates install on quit
            // A macOS notification once for each new version, for those who only use Tidymint from the menu bar.
            if let v, UserDefaults.standard.string(forKey: "upd-notified") != v, !CommandLine.arguments.contains("--demo") {
                UserDefaults.standard.set(v, forKey: "upd-notified")
                self.notify(t("Tidymint \(v) is available", "Đã có Tidymint \(v)"),
                            Updater.shared.showsOneClick ? t("Open Tidymint to update.", "Mở Tidymint để cập nhật.")
                                                         : t("Open Tidymint to download it.", "Mở Tidymint để tải về."))
            }
            guard force, v == nil else { return }
            // Manual check with nothing newer: say so, and tell "up to date" apart from "no answer" (record() stamps upd-last).
            let reached = (UserDefaults.standard.object(forKey: "upd-last") as? Date ?? .distantPast) >= started
            let f = DateFormatter(); f.dateFormat = "HH:mm"
            self.updResult = reached
                ? t("You have the latest version (\(Updates.current)). Checked at \(f.string(from: Date())).",
                    "Bạn đang dùng bản mới nhất (\(Updates.current)). Đã kiểm lúc \(f.string(from: Date())).")
                : t("Could not reach the update server. Check your internet connection and try again.",
                    "Không kết nối được máy chủ cập nhật. Kiểm tra mạng rồi thử lại.")
        }
    }

    func confirm(_ title: String, _ text: String, _ ok: String) -> Bool {
        let a = NSAlert()
        a.messageText = title; a.informativeText = text
        a.addButton(withTitle: ok); a.addButton(withTitle: t("Cancel", "Huỷ"))
        a.alertStyle = .warning
        return a.runModal() == .alertFirstButtonReturn
    }

    // Ignore list
    /// Ignore list: pick files or folders by hand (Finder dialog), besides right-click in the scan lists.
    func addIgnoredByPicker() {
        let p = NSOpenPanel()
        p.canChooseFiles = true; p.canChooseDirectories = true; p.allowsMultipleSelection = true
        p.prompt = t("Choose", "Chọn"); p.message = t("Files and folders you pick will never show up in scans.", "File và thư mục bạn chọn sẽ không bao giờ hiện trong kết quả quét.")
        if p.runModal() == .OK { for u in p.urls { ignore(u) } }
    }
    func ignore(_ u: URL) {
        IgnoreList.add(u.path); ignored = IgnoreList.paths
        for i in cats.indices { cats[i].items.removeAll { $0.url == u } }
        cats.removeAll { $0.items.isEmpty }
        large.removeAll { $0.url == u }
        lensNodes.removeAll { $0.url == u }
        let under = { (x: URL) in x == u || x.path.hasPrefix(u.path + "/") }
        leftovers.removeAll { under($0.url) }
        installers.removeAll { under($0.url) }
        for i in apps.indices { apps[i].related.removeAll { under($0.url) } }
        for i in dupes.indices { dupes[i].items.removeAll { under($0.url) } }
        dupes.removeAll { $0.items.count < 2 }
        for i in sysParts.indices { sysParts[i].items.removeAll { under($0.url) } }
    }
    func unignore(_ p: String) { IgnoreList.remove(p); ignored = IgnoreList.paths }
    // Measure with /usr/bin/du in parallel, show results progressively, cache by path.
    var lensToken = UUID()
    var sizeCache: [String: Int64] = [:]
    @Published var lensDone = 0
    @Published var lensTotal = 0
    @Published var lensCurrent = ""
    // Main window lifecycle (SwiftUI tears the view down when the window closes).
    private var trimLater: DispatchWorkItem?
    /// The main window appeared: also counts the page it shows, which `page.didSet` does not see (Clean Now is the first
    /// page, and the window reopens on the page it had).
    func windowShown() { trimLater?.cancel(); trimLater = nil; Usage.opened(String(describing: page)) }
    func windowGone() {
        trimLater?.cancel()
        trimMemory(deep: false)
        let w = DispatchWorkItem { [weak self] in MainActor.assumeIsolated { self?.trimMemory(deep: true) } }
        trimLater = w
        DispatchQueue.main.asyncAfter(deadline: .now() + 900, execute: w)
    }
    /// Called when the main window closes: give memory back while Tidymint sits in the menu bar.
    /// Thumbnails go at once (cheap to rebuild). After 15 minutes closed, idle Space Lens and Duplicates results go too;
    /// both pages then show their normal start state. Smart Clean and Large Files keep their results.
    func trimMemory(deep: Bool) {
        ThumbStore.cache.removeAllObjects()
        FileKind.clearMemo()
        if deep {
            if !lensBusy { stopLens(); lensPath = []; lensNodes = []; lensSel = []; lensFwd = []; sizeCache = [:] }
            if !dupBusy { dupes = []; dupMsg = "" }
        }
        malloc_zone_pressure_relief(nil, 0)   // hand freed pages back to macOS so the footprint really drops
    }

    func reveal(_ u: URL) { NSWorkspace.shared.activateFileViewerSelecting([u]) }
    /// Opens a file in the app the user set for its type; with no app set, macOS itself asks which app to use.
    func openFile(_ u: URL) { NSWorkspace.shared.open(u) }
    func openFile(_ u: URL, with app: URL) { NSWorkspace.shared.open([u], withApplicationAt: app, configuration: NSWorkspace.OpenConfiguration()) }

    func log(_ s: String) {
        // Self-tests work on their own files: their lines must not land in the user's activity log (18/11/2026).
        if CommandLine.arguments.contains("--selftest") { return }
        let p = Stats.path
        let df = DateFormatter(); df.dateFormat = "yyyy-MM-dd HH:mm"
        Usage.logged(s)
        let line = "\(df.string(from: Date())) | \(s) | free \(String(format: "%.0f", freeGB)) GB\n"
        if let h = FileHandle(forWritingAtPath: p) { h.seekToEndOfFile(); h.write(line.data(using: .utf8)!); try? h.close() }
        else { try? line.write(toFile: p, atomically: true, encoding: .utf8) }
    }
}
