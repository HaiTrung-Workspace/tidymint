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

/// Update check, always on (the switch in Settings went on 20/11/2026): at most once a day while the app runs, asks
/// update.tidymint.app (backup: tidymint.app, then GitHub) for the latest version number, with the usage counts when
/// the owner said yes to them (`Usage.consent`, 13/12/2026; otherwise tidymint.app, then GitHub, is asked); in
/// between, every 6 hours, only the version file on tidymint.app. Shows a line if it is newer; Core/Updater.swift installs
/// it (one click, or when the app quits).
/// A copy that must stay out of every count: the Dev build, and any Mac of the team
/// (`defaults write com.haitrung.diskcleanup internalUse -bool true`). Such a copy still learns about new versions,
/// from tidymint.app, but adds nothing to the checks, the Download clicks, usage statistics or the check-in card.
enum Uncounted {
    static var on: Bool { isDevBuild || UserDefaults.standard.bool(forKey: "internalUse") }
}

enum Updates {
    static let api = URL(string: "https://api.github.com/repos/HaiTrung-Workspace/tidymint/releases/latest")!
    static let page = URL(string: "https://github.com/HaiTrung-Workspace/tidymint/releases/latest")!
    /// Where the Download button goes: update.tidymint.app counts the click by version and passes the browser on to `page`.
    static var download: URL {
        if !Usage.on { return page }   // uncounted copy, or the owner has not said yes
        return URL(string: "https://update.tidymint.app/update?from=\(current)") ?? page
    }
    static var current: String { Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "0" }
    static func parts(_ v: String) -> [Int] { v.trimmingCharacters(in: CharacterSet(charactersIn: "vV")).split(separator: ".").map { Int($0) ?? 0 } }
    static func newer(_ a: String, than b: String) -> Bool {
        let x = parts(a), y = parts(b)
        for i in 0..<max(x.count, y.count) { let p = i < x.count ? x[i] : 0, q = i < y.count ? y[i] : 0; if p != q { return p > q } }
        return false
    }
    /// Calls back with the newer version string, or nil. update.tidymint.app (the counted check, with the usage counts)
    /// at most once a day; in between, every 6 hours, only the version file on the website, which counts and sends
    /// nothing (20/11/2026: a new version reached people too slowly). Under 6 hours since any check: no network.
    /// `source`: "w" from the window, "b" from the hourly look while the app sits in the menu bar.
    static func check(force: Bool = false, source: String = "w", _ done: @escaping (String?) -> Void) {
        let ud = UserDefaults.standard
        let last = ud.object(forKey: "upd-last") as? Date ?? .distantPast
        let any = max(last, ud.object(forKey: "upd-last-any") as? Date ?? .distantPast)
        if !force, Date().timeIntervalSince(any) < 6 * 3600 {
            let cached = ud.string(forKey: "upd-latest") ?? ""
            done(newer(cached, than: current) ? cached : nil); return
        }
        if !force, Date().timeIntervalSince(last) < 86400 {
            var req = URLRequest(url: site); req.timeoutInterval = 6; req.cachePolicy = .reloadIgnoringLocalCacheData
            URLSession.shared.dataTask(with: req) { data, resp, _ in
                let code = (resp as? HTTPURLResponse)?.statusCode ?? 0
                let v = data.flatMap { String(data: $0, encoding: .utf8) }?.trimmingCharacters(in: .whitespacesAndNewlines)
                DispatchQueue.main.async {
                    if code == 200, let v, v.range(of: #"^v?\d+(\.\d+){1,3}$"#, options: .regularExpression) != nil {
                        ud.set(Date(), forKey: "upd-last-any"); ud.set(v, forKey: "upd-latest")
                        done(newer(v, than: current) ? v : nil)
                    } else {
                        let cached = ud.string(forKey: "upd-latest") ?? ""
                        done(newer(cached, than: current) ? cached : nil)
                    }
                }
            }.resume()
            return
        }
        // Plain text first: update.tidymint.app (counts the check per day; code in backend/update-worker.js), then the
        // copy on the website, then GitHub's API. Each is tried only if the one before gave no version.
        func plain(_ urls: [URL], _ fallback: @escaping () -> Void) {
            guard let u = urls.first else { fallback(); return }
            var req = URLRequest(url: u); req.timeoutInterval = 6; req.cachePolicy = .reloadIgnoringLocalCacheData
            URLSession.shared.dataTask(with: req) { data, resp, _ in
                let code = (resp as? HTTPURLResponse)?.statusCode ?? 0
                if code == 200, let d = data, let v = String(data: d, encoding: .utf8)?.trimmingCharacters(in: .whitespacesAndNewlines),
                   v.range(of: #"^v?\d+(\.\d+){1,3}$"#, options: .regularExpression) != nil {   // a Wi-Fi login page also answers 200
                    if u.host == counter.host { Usage.checked() }
                    DispatchQueue.main.async { record(v, done) }; return
                }
                plain(Array(urls.dropFirst()), fallback)
            }.resume()
        }
        plain(firstURLs(source: source)) {
            var r2 = URLRequest(url: api); r2.timeoutInterval = 8
            r2.setValue("application/vnd.github+json", forHTTPHeaderField: "Accept")
            URLSession.shared.dataTask(with: r2) { data, _, _ in
                var tag: String? = nil
                if let d = data, let j = try? JSONSerialization.jsonObject(with: d) as? [String: Any], let tg = j["tag_name"] as? String { tag = tg }
                DispatchQueue.main.async { if let tg = tag { record(tg, done) } else { done(nil) } }
            }.resume()
        }
    }
    /// The plain-text places a daily check asks, in order: update.tidymint.app (counted, with the usage counts) only
    /// when counting is on (`Usage.on`); otherwise the version file on the website alone.
    static func firstURLs(source: String) -> [URL] {
        Usage.on ? [Usage.stamped(counter, source: source), site] : [site]
    }
    static let counter = URL(string: "https://update.tidymint.app/version")!
    static let site = URL(string: "https://tidymint.app/version.txt")!
    private static func record(_ v: String, _ done: (String?) -> Void) {
        let ud = UserDefaults.standard
        ud.set(Date(), forKey: "upd-last"); ud.set(v, forKey: "upd-latest")
        done(newer(v, than: current) ? v : nil)
    }
}

// MARK: - Usage statistics

/// A few counts a day, sent once for each daily update check, only after the owner said yes (`consent`: a card in Clean
/// Now, then a switch in Settings, 13/12/2026; from 20/11 to then they were sent unasked). From 1.0.2 the report of a
/// run's first check goes as the app quits, see `checked`. Never from an uncounted copy, a demo or a self-test run. Fields and their shapes: backend/update-worker.js.
/// From 1.0.1 the counts are also kept by the Mac's own day: which pages were opened (`pageKeys`) and what was done
/// (`actKeys`), so a copy that was not opened for three days still reports three days, not one (04/12/2026).
enum Usage {
    static let endpoint = URL(string: "https://update.tidymint.app/usage")!
    /// A build with more tools adds their counts here at launch, and their switches to `moreTools`.
    static var keys = ["opens", "cleans", "cleaned_mb", "uninstalls", "angle", "drop", "bar", "intro", "intro_on"]
    /// Per-day counts, in the order of PAGE_KEYS and ACT_KEYS in backend/update-worker.js (twenty at most each). A page
    /// key is the name of a `Page` case. One clean is one press of a Clean button that moved something.
    static let pageKeys = ["smart", "cleanup", "byapp", "large", "lens", "trash", "ignore", "cloud", "settings", "apps", "dupes",
                           "startup", "stats", "contact", "menubar", "windows", "shelf", "organize", "clip"]
    static let actKeys = ["opens", "clean_smart", "clean_junk", "clean_large", "clean_lens", "clean_dupes", "clean_byapp", "clean_apps",
                          "clean_cloud", "cleaned_mb", "uninstalls", "undo", "empty_trash", "angle", "drop", "bar", "clip", "sort",
                          "plus_view", "buy_click"]
    /// More per-day counts (from 1.0.1, 04/12/2026), in the order of MORE_KEYS in backend/update-worker.js: a scan
    /// finished on each page; how much the junk scan found (under 1 GB, 1 to 10 GB, over 10 GB); minutes the main window
    /// was open while Tidymint was the app in front; items a clean could not move; Finder scripts that failed. From 1.0.2
    /// (09/12/2026) the items a clean could not move also by reason: macOS gave no permission, outside the safe area, gone
    /// before the move, anything else (`VM.trash`). Nineteen doubles; Analytics Engine takes twenty.
    static let moreKeys = ["scan_smart", "scan_cleanup", "scan_large", "scan_lens", "scan_dupes", "scan_byapp", "scan_apps",
                           "scan_cloud", "scan_startup", "found_lt1", "found_1_10", "found_gt10", "win_min", "refused", "finder_err",
                           "refused_perm", "refused_safe", "refused_gone", "refused_other"]
    static var moreTools: () -> [Bool] = { [] }
    /// One character a build may add to the check ("p"), empty when it has nothing to say.
    static var plan: () -> String = { "" }
    /// Whether Full Disk Access was granted at the last look (`VM.checkFullDiskAccess`); nil before the first one.
    static var fullDisk: Bool? = nil
    /// The chip: "a" Apple silicon, "x" Intel. Asked of macOS, so a copy running under Rosetta still says "a".
    static let chip: String = {
        var v: Int32 = 0; var n = MemoryLayout<Int32>.size
        return sysctlbyname("hw.optional.arm64", &v, &n, nil, 0) == 0 && v == 1 ? "a" : "x"
    }()
    /// Self-test only (`usage-days`): its own settings, server and clock, and counting is on even in a Dev build.
    static var test: (d: UserDefaults, base: URL, now: () -> Date)? = nil
    private static var d: UserDefaults { test?.d ?? .standard }
    private static let q = DispatchQueue(label: "app.tidymint.usage")
    private static var quiet: Bool { test == nil && (Uncounted.on || CommandLine.arguments.contains("--demo") || selfTesting) }
    /// Days kept on the Mac until a report goes out.
    static let keepDays = 14

    static var on: Bool { !quiet && consent == true }

    // Consent (13/12/2026). Asked once, on a card in Clean Now (`UsageConsentCard`), and kept as a switch in Settings.
    // Until the person says yes nothing is counted or sent, the update check asks the website's version file (GitHub if
    // the website does not answer) and
    // the Download button goes straight to GitHub: silence is not consent.
    /// The answer; nil: not asked yet.
    static var consent: Bool? {
        guard d.string(forKey: "usage.consent.version") == consentVersion else { return nil }
        return d.object(forKey: "usage.consent") as? Bool
    }
    /// The date of what the card asks to send. Change it when what is sent changes: a yes or no given to other counts is
    /// asked again. New words for the same counts keep it (14/12/2026, 1.0.4: shorter card, earlier answers stand).
    static let consentVersion = "2026-12-13"
    /// The proof of the answer, kept on this Mac only: when it was given, to which words, and where ("card", "settings").
    static var consentRecord: (at: Date, version: String, from: String)? {
        guard let at = d.object(forKey: "usage.consent.at") as? Date, let v = d.string(forKey: "usage.consent.version"),
              let f = d.string(forKey: "usage.consent.from") else { return nil }
        return (at, v, f)
    }
    /// The card shows: a copy that would count, not asked yet.
    static var asks: Bool { !quiet && consent == nil }
    /// The answer, from the card or the switch. With the first answer, counts an earlier version kept without asking
    /// are dropped; with a no, also what was kept since and this copy's random number.
    static func setConsent(_ yes: Bool, from: String) {
        let first = consent == nil
        d.set(yes, forKey: "usage.consent")
        d.set(Date(), forKey: "usage.consent.at"); d.set(consentVersion, forKey: "usage.consent.version"); d.set(from, forKey: "usage.consent.from")
        if first || !yes {
            q.sync { d.removeObject(forKey: "usage.counts"); d.removeObject(forKey: "usage.days"); reportOwed = false }
        }
        // A no ends this copy's random number; so does the first answer, so the reports sent before anyone asked
        // (up to 1.0.2) cannot be tied to those sent with a yes. "usage.first" stays with a first yes: the copy
        // reported before, so it is not counted as a new install.
        if first || !yes { d.removeObject(forKey: "usage.id") }
        if !yes { d.removeObject(forKey: "usage.first"); clock?.invalidate(); clock = nil }
        if yes && windowOpen { startClock() }
    }
    /// Self-test only: waits until every count queued so far is kept.
    static func settle() { q.sync {} }
    /// A random number for this copy of the app.
    static var id: String {
        if let v = d.string(forKey: "usage.id"), v.count == 32 { return v }
        let v = UUID().uuidString.replacingOccurrences(of: "-", with: "").lowercased()
        d.set(v, forKey: "usage.id"); return v
    }
    static var days: Int {
        guard let f = d.object(forKey: "firstOpenDate") as? Date else { return 0 }
        return max(0, Int(now.timeIntervalSince(f) / 86400))
    }
    private static var now: Date { test?.now() ?? Date() }
    /// The Mac's own day, "2026-12-12".
    static var today: String {
        let f = DateFormatter(); f.locale = Locale(identifier: "en_US_POSIX"); f.calendar = Calendar(identifier: .gregorian)
        f.timeZone = .current; f.dateFormat = "yyyy-MM-dd"
        return f.string(from: now)
    }
    /// Which tools are switched on: Mintangle, Mintdrop, Mintbar, open at login, menu bar icon.
    static var tools: String {
        let login = SMAppService.mainApp.status == .enabled
        let flags = [d.bool(forKey: "mt.enabled"), d.bool(forKey: "sh.enabled"), d.bool(forKey: "mb.enabled"), login,
                     d.object(forKey: "showMenuBar") as? Bool ?? true] + moreTools()
        return flags.map { $0 ? "1" : "0" }.joined()
    }
    typealias Days = [String: [String: [String: Int]]]   // day -> "p" pages / "a" acts -> key -> count
    /// Adds counts to what is kept, today's or given ones (a report that did not go out comes back here).
    private static func add(_ totals: [String: Int], _ perDay: Days) {
        // Also a report that did not get through: after a no given while it was on its way, it is not kept.
        guard on else { return }
        var c = d.dictionary(forKey: "usage.counts") as? [String: Int] ?? [:]
        for (k, n) in totals where n > 0 { c[k] = min((c[k] ?? 0) + n, 10_000_000) }
        if !c.isEmpty { d.set(c, forKey: "usage.counts") }
        guard !perDay.isEmpty else { return }
        var all = d.dictionary(forKey: "usage.days") as? Days ?? [:]
        for (day, parts) in perDay { for (part, kv) in parts { for (k, n) in kv where n > 0 {
            all[day, default: [:]][part, default: [:]][k] = min((all[day]?[part]?[k] ?? 0) + n, 10_000_000)
        } } }
        for old in all.keys.sorted().dropLast(keepDays) { all.removeValue(forKey: old) }
        d.set(all, forKey: "usage.days")
    }
    /// One more use of a tool today. Nothing is kept until the owner says yes (`consent`).
    static func count(_ key: String, _ n: Int = 1) {
        let total = keys.contains(key), part = actKeys.contains(key) ? "a" : moreKeys.contains(key) ? "m" : nil
        guard n > 0, total || part != nil, on else { return }
        let day = today
        q.async { add(total ? [key: n] : [:], part.map { [day: [$0: [key: n]]] } ?? [:]) }
    }
    /// A scan finished on a page (`VM.markDone`).
    static func scanned(_ page: String) { count("scan_" + page) }
    /// What the junk scan found, as one of three sizes.
    static func found(_ bytes: Int64) { count(bytes < 1_000_000_000 ? "found_lt1" : bytes <= 10_000_000_000 ? "found_1_10" : "found_gt10") }
    /// The main window is on screen (`RootView` appears and goes). A minute counts when it is open, Tidymint is the app
    /// in front and the Mac had a key press, click or pointer move in the last 2 minutes, looked at once a minute.
    static var windowOpen = false { didSet { if windowOpen { startClock() } else { clock?.invalidate(); clock = nil } } }
    private static var clock: Timer?
    /// When the clock first started: a later start keeps that beat, so stopping it with the window counts exactly the
    /// minutes a clock left running would have counted.
    private static var clockOrigin: Date?
    private static func startClock() {
        guard clock == nil, on else { return }
        let origin = clockOrigin ?? Date(); clockOrigin = origin
        let beats = (Date().timeIntervalSince(origin) / 60).rounded(.down) + 1
        let tm = Timer(fire: origin.addingTimeInterval(beats * 60), interval: 60, repeats: true) { _ in
            // Seconds since the last input of any kind; macOS answers without asking for a permission.
            let idle = CGEventSource.secondsSinceLastEventType(.combinedSessionState, eventType: CGEventType(rawValue: ~0)!)
            DispatchQueue.main.async { tick(active: NSApp.isActive, idle: idle) }
        }
        tm.tolerance = 6   // macOS may fire it with other timers; the beat itself stays on the minute
        RunLoop.main.add(tm, forMode: .default); clock = tm
    }
    /// One look of the minute clock (the self-test calls it directly).
    static func tick(active: Bool, idle: Double = 0) { if windowOpen && active && idle < 120 { count("win_min") } }
    /// A page of the main window was opened (the name of its `Page` case).
    static func opened(_ page: String) {
        guard on, pageKeys.contains(page) else { return }
        let day = today
        q.async { add([:], [day: ["p": [page: 1]]]) }
    }
    /// A Clean button moved something to the Trash: smart (Clean Now), junk, large, lens, dupes, byapp, apps, cloud.
    static func cleaned(_ kind: String) { count("cleans"); count("clean_" + kind) }
    /// A line of the activity log: an uninstall, and how much a line freed. Cleans are counted where they happen
    /// (`cleaned`): up to 1.0.0 every line counted as one, Undo and Mintdrop moves included.
    static func logged(_ line: String) {
        guard on, !line.hasPrefix("ERROR") else { return }
        if line.hasPrefix("Uninstalled") || line.hasPrefix("Đã gỡ") { count("uninstalls") }
        count("cleaned_mb", Int(Stats.freedBytes(line) / 1_000_000))
    }
    /// The update check address with the few extra fields.
    static func stamped(_ url: URL, source: String) -> URL {
        guard on, var c = URLComponents(url: url, resolvingAgainstBaseURL: false) else { return url }
        let n = days, age = n < 1 ? "d0" : n < 7 ? "d1" : n < 30 ? "d7" : n < 90 ? "d30" : "d90"
        c.queryItems = [URLQueryItem(name: "f", value: d.bool(forKey: "usage.first") ? "0" : "1"),
                        URLQueryItem(name: "a", value: age), URLQueryItem(name: "s", value: source == "b" ? "b" : "w"),
                        URLQueryItem(name: "l", value: appLang == "vi" ? "vi" : "en"),
                        URLQueryItem(name: "t", value: tools), URLQueryItem(name: "i", value: id)]
        let p = plan()
        if !p.isEmpty { c.queryItems?.append(URLQueryItem(name: "p", value: p)) }
        if let f = fullDisk { c.queryItems?.append(URLQueryItem(name: "fda", value: f ? "1" : "0")) }
        c.queryItems?.append(URLQueryItem(name: "cpu", value: chip))
        // Permissions macOS has granted (asked without a prompt), the theme, and whether a new version installs on quit.
        c.queryItems?.append(URLQueryItem(name: "ax", value: AXIsProcessTrusted() ? "1" : "0"))
        c.queryItems?.append(URLQueryItem(name: "sr", value: CGPreflightScreenCaptureAccess() ? "1" : "0"))
        c.queryItems?.append(URLQueryItem(name: "th", value: appTheme))
        c.queryItems?.append(URLQueryItem(name: "au", value: (d.object(forKey: "upd-auto") as? Bool ?? true) ? "1" : "0"))
        return c.url ?? url
    }
    /// The report `checked` sends: the totals since the last one, and each day kept (oldest first).
    static func report() -> (body: [String: Any], totals: [String: Int], perDay: Days) {
        var c = d.dictionary(forKey: "usage.counts") as? [String: Int] ?? [:]
        let all = d.dictionary(forKey: "usage.days") as? Days ?? [:]
        let totals = c
        c["days"] = days
        let list: [[String: Any]] = all.keys.sorted().suffix(keepDays).map { k in ["d": k, "p": all[k]?["p"] ?? [:], "a": all[k]?["a"] ?? [:], "m": all[k]?["m"] ?? [:]] }
        return (["i": id, "d": c, "days": list], totals, all)
    }
    /// What `quitting` did with the report.
    enum Quit { case nothing, sent, kept, gaveUp }
    /// From 1.0.2 the report no longer goes with the first check of a run of the app: that check comes as the window
    /// first opens, so the report held the opening and nothing of what was then done, and a copy that was used once
    /// and never checked again never sent it. The first check of a run now leaves the report owed, and it goes as the
    /// app quits (`quitting`). A later check in the same run (the app stayed open past a day) sends at once, as before.
    /// So there is still one report at most for each check that reached update.tidymint.app. Both read and written on `q`.
    private static var checkedThisRun = false, reportOwed = false
    static var owed: Bool { q.sync { reportOwed } }
    /// Self-test only: as if the app had just been started.
    static func newRun() { q.sync { checkedThisRun = false; reportOwed = false } }
    /// After a check that reached update.tidymint.app. `done` says whether a report went out now.
    static func checked(_ done: ((Bool) -> Void)? = nil) {
        guard on else { done?(false); return }
        d.set(true, forKey: "usage.first")
        q.async {
            if !checkedThisRun { checkedThisRun = true; reportOwed = true; done?(false); return }
            reportOwed = false
            send(keep: { true }, done)
        }
    }
    /// Sends the counts gathered since the last report, then starts again from zero. Called on `q`. When the report
    /// does not get through, its counts are kept for the next one, unless `keep` says no by then.
    private static func send(keep: @escaping () -> Bool, _ done: ((Bool) -> Void)?) {
        let r = report()
        guard let body = try? JSONSerialization.data(withJSONObject: r.body) else { done?(false); return }
        var req = URLRequest(url: test.map { $0.base.appendingPathComponent("usage") } ?? endpoint)
        req.httpMethod = "POST"; req.timeoutInterval = 10; req.httpBody = body
        req.setValue("application/json", forHTTPHeaderField: "Content-Type")
        d.removeObject(forKey: "usage.counts"); d.removeObject(forKey: "usage.days")
        URLSession.shared.dataTask(with: req) { _, resp, err in
            let ok = err == nil && (200..<300).contains((resp as? HTTPURLResponse)?.statusCode ?? 0)
            q.async { if !ok && keep() { add(r.totals, r.perDay) }; done?(ok) }
        }.resume()
    }
    private final class QuitState { var answer: Quit?; var gaveUp = false }   // read and written on `q`
    /// As the app quits (applicationWillTerminate), before a new version is installed: sends the report this run owes
    /// and waits for the answer, `wait` seconds at most. A request that is fired and not waited for does not leave the
    /// Mac. No answer in time: the request has usually arrived, and the Worker adds reports up, so it is not kept for
    /// a second send. A plain failure (no network) keeps the counts, as ever. (Measured 07/12/2026.)
    @discardableResult static func quitting(wait: TimeInterval = 1.5) -> Quit {
        guard on, q.sync(execute: { let o = reportOwed; reportOwed = false; return o }) else { return .nothing }
        let state = QuitState(), sem = DispatchSemaphore(value: 0)
        q.async { send(keep: { !state.gaveUp }) { ok in state.answer = ok ? .sent : .kept; sem.signal() } }
        _ = sem.wait(timeout: .now() + wait)
        return q.sync { if state.answer == nil { state.gaveUp = true }; return state.answer ?? .gaveUp }
    }
}

// MARK: - Feedback & newsletter

/// Where feedback and newsletter sign-ups go. `endpoint` is a Google Apps Script web app that appends
/// one row per submission to a Google Sheet (see backend/Code.gs). No email address is published on purpose.
enum Backend {
    static let endpoint = "https://script.google.com/macros/s/AKfycbz07aYQ8kI0u0OV842dt-LxeN5TedqfOzNvhmuVAPmgXdcIGtpzI-GNwLE_kiUMiGDKag/exec"
    /// Public privacy policy (PRIVACY.md on GitHub). The link is hidden while empty.
    static let privacyURL = "https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md"
    static let consentVersion = "2026-10"
    static var newsletterText: String {
        t("Get the latest updates. Unsubscribe any time.",
          "Nhận thông tin cập nhật mới nhất. Huỷ bất kỳ lúc nào.")
    }
    static var systemInfo: [String: String] {
        let v = ProcessInfo.processInfo.operatingSystemVersion
        var model = "Mac"
        var size = 0; sysctlbyname("hw.model", nil, &size, nil, 0)
        if size > 0 { var buf = [CChar](repeating: 0, count: size); sysctlbyname("hw.model", &buf, &size, nil, 0); model = String(cString: buf) }
        return ["app": Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "?",
                "macos": "\(v.majorVersion).\(v.minorVersion).\(v.patchVersion)", "model": model, "lang": appLang]
    }
    static func send(_ fields: [String: String], done: @escaping @MainActor (Bool) -> Void) {
        guard let url = URL(string: endpoint), !endpoint.isEmpty else { Task { @MainActor in done(false) }; return }
        var req = URLRequest(url: url); req.httpMethod = "POST"; req.timeoutInterval = 20
        req.setValue("text/plain;charset=utf-8", forHTTPHeaderField: "Content-Type")
        req.httpBody = try? JSONSerialization.data(withJSONObject: fields)
        URLSession.shared.dataTask(with: req) { data, resp, err in
            let ok = err == nil && ((resp as? HTTPURLResponse)?.statusCode ?? 0) < 400
                && (String(data: data ?? Data(), encoding: .utf8) ?? "").contains("ok")
            Task { @MainActor in done(ok) }
        }.resume()
    }
    static func validEmail(_ e: String) -> Bool {
        e.range(of: #"^[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}$"#, options: [.regularExpression, .caseInsensitive]) != nil
    }
}
