import AppKit

/// `--selftest usage-days <base URL> <out>` (04/12/2026): the usage counts kept by day, what the update check adds,
/// what one report carries, that a report the server refuses is kept for the next one, and what the update Worker
/// writes from it. From 1.0.2 also when the report goes: not with the first check of a run of the app but as the app
/// quits, so that it carries what was done in between. Runs against `node backend/update-dev-server.mjs <port>` with its own settings suite and clock, so
/// neither this Mac's counts nor update.tidymint.app are touched.
@MainActor
enum UsageTest {
    static func run(_ base: URL) {
        var ok = 0, bad = 0
        func check(_ name: String, _ c: Bool) { if c { ok += 1 } else { bad += 1 }; SelfTest.say("\(c ? "ok  " : "FAIL") \(name)") }
        func finish() {
            Usage.test = nil; Usage.fullDisk = nil
            UserDefaults().removePersistentDomain(forName: suite)
            SelfTest.say("result \(ok)/\(ok + bad)"); exit(bad == 0 ? 0 : 1)
        }
        let suite = "tidymint.selftest.usage"
        UserDefaults().removePersistentDomain(forName: suite)
        guard let d = UserDefaults(suiteName: suite) else { check("settings suite", false); finish(); return }
        var clock = Date().addingTimeInterval(-2 * 86400)
        Usage.test = (d, base, { clock })
        d.set(Date().addingTimeInterval(-10 * 86400), forKey: "firstOpenDate")
        let vm = sharedVM
        let keepPage = vm.page
        func call(_ path: String, post: Bool = false, _ done: @escaping (Data?) -> Void) {
            var r = URLRequest(url: base.appendingPathComponent(path)); r.httpMethod = post ? "POST" : "GET"
            URLSession.shared.dataTask(with: r) { data, _, _ in DispatchQueue.main.async { done(data) } }.resume()
        }
        func perDay() -> [String: [String: [String: Int]]] { Usage.settle(); return (Usage.report().body["days"] as? [[String: Any]] ?? []).reduce(into: [:]) { m, e in
            m[e["d"] as? String ?? ""] = ["p": e["p"] as? [String: Int] ?? [:], "a": e["a"] as? [String: Int] ?? [:], "m": e["m"] as? [String: Int] ?? [:]] } }

        // 1. Two days of use, two days ago and today.
        let day1 = Usage.today
        Usage.count("opens"); Usage.opened("smart"); Usage.opened("smart"); Usage.cleaned("smart"); Usage.count("cleaned_mb", 40)
        Usage.logged("Undo: put back 2 items, skipped 0, failed 0.")              // up to 1.0.0 this counted as a clean
        Usage.logged("Mintdrop: dragged 3 items to Desktop.")
        Usage.opened("not-a-page"); Usage.count("not-a-key")
        clock = Date()
        let day2 = Usage.today
        vm.page = .trash; vm.page = .stats                                       // the page hook
        vm.windowShown()                                                         // the window opens on Statistics: counted too
        vm.finished(.large, 2, 1_000_000, 0)                                     // the clean hook
        vm.finished(.apps, 1, 1_000_000, 0)                                      // an uninstall: not a clean
        Usage.count("undo"); Usage.count("buy_click"); Usage.count("plus_view")
        // The five more measures (from 1.0.1): scans finished, what the junk scan found, minutes of window use, items
        // a clean could not move, Finder scripts that failed.
        let keepFresh = vm.fresh
        vm.markDone(.dupes); vm.markDone(.cleanup); vm.markDone(.cleanup)
        vm.fresh = keepFresh
        Usage.found(500_000_000); Usage.found(5_000_000_000); Usage.found(10_000_000_000); Usage.found(20_000_000_000)
        let keepOpen = Usage.windowOpen
        Usage.windowOpen = true; Usage.tick(active: true); Usage.tick(active: true, idle: 30); Usage.tick(active: false)
        Usage.tick(active: true, idle: 300)                                     // nobody at the Mac: not a minute of use
        Usage.windowOpen = false; Usage.tick(active: true)
        Usage.windowOpen = keepOpen
        let refused = vm.trash([URL(fileURLWithPath: "/System/tidymint-selftest-missing")], label: "selftest")
        let finder = FinderOps.run("error \"selftest\" number -1")
        vm.page = keepPage; vm.doneInfo = nil
        let days = perDay()
        check("two days kept, by the Mac's own day", days.keys.sorted() == [day1, day2].sorted() && day1 != day2)
        check("day 1 pages: smart opened twice", days[day1]?["p"] == ["smart": 2])
        check("day 1 acts: opens, one Clean Now, 40 MB", days[day1]?["a"] == ["opens": 1, "clean_smart": 1, "cleaned_mb": 40])
        check("day 2 pages from the page hook, and the page the window opens on", days[day2]?["p"]?["trash"] == 1 && days[day2]?["p"]?["stats"] == 2)
        check("day 2 acts: Large Files clean, Undo, buy window shown and clicked; no clean for the uninstall",
              days[day2]?["a"]?["clean_large"] == 1 && days[day2]?["a"]?["undo"] == 1 && days[day2]?["a"]?["plus_view"] == 1
              && days[day2]?["a"]?["buy_click"] == 1 && days[day2]?["a"]?["clean_apps"] == nil)
        check("day 2 more: scans by page, found sizes, 2 window minutes, 1 refused (outside the safe area), 1 Finder error",
              days[day2]?["m"] == ["scan_dupes": 1, "scan_cleanup": 2, "found_lt1": 1, "found_1_10": 2, "found_gt10": 1,
                                   "win_min": 2, "refused": 1, "refused_safe": 1, "finder_err": 1] && refused.1 == 1 && { if case .failed = finder { return true }; return false }())
        check("day 1 has no more counts", days[day1]?["m"] == [:])
        let totals = Usage.report().totals
        check("totals: two real cleans, Undo and Mintdrop lines not counted as cleans", totals["cleans"] == 2 && totals["opens"] == 1)
        check("unknown page and key are dropped", days.values.allSatisfy { $0["p"]?["not-a-page"] == nil && $0["a"]?["not-a-key"] == nil })

        // 2. The update check carries Full Disk Access and the chip.
        Usage.fullDisk = false
        let url = Usage.stamped(base.appendingPathComponent("version"), source: "w")
        let q = URLComponents(url: url, resolvingAgainstBaseURL: false)?.queryItems ?? []
        let v = { (k: String) in q.first { $0.name == k }?.value }
        check("check: fda=0, cpu a or x, install number", v("fda") == "0" && ["a", "x"].contains(v("cpu") ?? "") && v("i") == Usage.id)
        d.set(false, forKey: "upd-auto")
        let url2 = Usage.stamped(base.appendingPathComponent("version"), source: "w")
        let q2 = URLComponents(url: url2, resolvingAgainstBaseURL: false)?.queryItems ?? []
        let v2 = { (k: String) in q2.first { $0.name == k }?.value }
        check("check: Accessibility, Screen Recording 1 or 0, theme, install on quit 1 then 0",
              ["0", "1"].contains(v("ax") ?? "") && ["0", "1"].contains(v("sr") ?? "") && v("th") == appTheme && v("au") == "1" && v2("au") == "0")

        func usagePoints(_ data: Data?) -> Int {
            ((data.flatMap { try? JSONSerialization.jsonObject(with: $0) } as? [[String: Any]]) ?? []).filter { ($0["blobs"] as? [String])?.first == "usage" }.count
        }
        call("fake/reset", post: true) { _ in
            URLSession.shared.dataTask(with: url) { _, _, _ in DispatchQueue.main.async {
                // 3. (1.0.2) The first check of a run of the app sends nothing: the report waits for the quit.
                Usage.newRun()
                Usage.checked { sent in DispatchQueue.main.async {
                    Usage.settle()
                    call("fake/points") { data in
                        check("first check of a run: nothing sent, counts kept, a report owed",
                              !sent && usagePoints(data) == 0 && Usage.owed && perDay() == days && Usage.report().totals == totals)
                        // 4. (1.0.2) Quitting with no network: the counts stay for the next report.
                        let live = Usage.test
                        Usage.test = (d, URL(string: "http://127.0.0.1:1")!, { clock })
                        let offline = Usage.quitting()
                        Usage.test = live
                        Usage.settle()
                        check("quit with no network: counts kept", offline == .kept && perDay() == days && Usage.report().totals == totals)
                        check("quit with nothing owed sends nothing", !Usage.owed && Usage.quitting() == .nothing)
                        // 5. A later check in the same run (the app ran through the night) sends at once. The server
                        // refuses the report: everything is kept for the next one.
                        call("fake/fail", post: true) { _ in
                            Usage.checked { sent in DispatchQueue.main.async {
                                check("refused report says so", !sent)
                                Usage.settle()
                                check("refused report: counts kept, nothing owed", perDay() == days && Usage.report().totals == totals && !Usage.owed)
                                // 6. (1.0.2) The quit sends the owed report, with what was counted after the check:
                                // nothing left on the Mac, and the Worker wrote what was sent.
                                Usage.newRun()
                                Usage.checked { early in DispatchQueue.main.async {
                                    Usage.count("undo")
                                    Usage.settle()
                                    let quit = Usage.quitting()
                                    check("report sent as the app quits, not with the check", !early && quit == .sent)
                                    Usage.settle()
                                    check("nothing left after a sent report", perDay().isEmpty && Usage.report().totals.isEmpty)
                                    call("fake/points") { data in
                                        let pts = (data.flatMap { try? JSONSerialization.jsonObject(with: $0) } as? [[String: Any]]) ?? []
                                        func blobs(_ p: [String: Any]) -> [String] { p["blobs"] as? [String] ?? [] }
                                        func nums(_ p: [String: Any]) -> [Double] { p["doubles"] as? [Double] ?? [] }
                                        let check1 = pts.first { blobs($0).first?.hasPrefix("Tidymint") == true }
                                        check("Worker: check point has fda 0 and the chip after the IP", check1.map { blobs($0).count == 18 && blobs($0)[12] == "0" && blobs($0)[13] == Usage.chip } ?? false)
                                        check("Worker: check point has ax, sr, theme and install on quit after the chip",
                                              check1.map { blobs($0).count == 18 && ["0", "1"].contains(blobs($0)[14]) && ["0", "1"].contains(blobs($0)[15]) && blobs($0)[16] == appTheme && blobs($0)[17] == "1" } ?? false)
                                        let usage = pts.filter { blobs($0).first == "usage" }
                                        check("Worker: one usage point, cleans 2", usage.count == 1 && nums(usage[0]).count > 1 && nums(usage[0])[1] == 2)
                                        let pages = pts.filter { blobs($0).first == "pages" }, acts = pts.filter { blobs($0).first == "acts" }
                                        check("Worker: a pages and an acts point for each day, no IP, with the install number",
                                              Set(pages.map { blobs($0)[4] }) == [day1, day2] && Set(acts.map { blobs($0)[4] }) == [day1, day2]
                                              && (pages + acts).allSatisfy { blobs($0).count == 10 && blobs($0)[9] == Usage.id })
                                        let p1 = pages.first { blobs($0)[4] == day1 }.map(nums) ?? []
                                        let a2 = acts.first { blobs($0)[4] == day2 }.map(nums) ?? []
                                        func at(_ list: [String], _ k: String) -> Int { list.firstIndex(of: k) ?? 99 }
                                        check("Worker: values land in the PAGE_KEYS and ACT_KEYS order",
                                              p1.count == 19 && p1[at(Usage.pageKeys, "smart")] == 2
                                              && a2.count == 20 && a2[at(Usage.actKeys, "clean_large")] == 1 && a2[at(Usage.actKeys, "buy_click")] == 1)
                                        let more = pts.filter { blobs($0).first == "more" }
                                        let m2 = more.first.map(nums) ?? []
                                        check("Worker: one more point, for day 2 only, in the MORE_KEYS order, no IP",
                                              more.count == 1 && blobs(more[0])[4] == day2 && blobs(more[0]).count == 10 && blobs(more[0])[9] == Usage.id
                                              && m2.count == 19 && m2[at(Usage.moreKeys, "scan_cleanup")] == 2 && m2[at(Usage.moreKeys, "found_1_10")] == 2
                                              && m2[at(Usage.moreKeys, "win_min")] == 2 && m2[at(Usage.moreKeys, "finder_err")] == 1
                                              && m2[at(Usage.moreKeys, "refused_safe")] == 1)
                                        check("Worker: what was counted after the check went with the quit report (Undo twice on day 2)",
                                              a2.count == 20 && a2[at(Usage.actKeys, "undo")] == 2)
                                        // 7. (1.0.2) The server is slow: the quit stops waiting, and the report that
                                        // left is not kept for a second send.
                                        call("fake/slow", post: true) { _ in
                                            Usage.newRun(); Usage.count("opens")
                                            Usage.checked { _ in DispatchQueue.main.async {
                                                Usage.settle()
                                                let t0 = Date()
                                                let slow = Usage.quitting(wait: 0.5)
                                                let took = Date().timeIntervalSince(t0)
                                                DispatchQueue.main.asyncAfter(deadline: .now() + 2.5) {
                                                    Usage.settle()
                                                    call("fake/points") { data in
                                                        check("slow server: the quit gives up after its wait, nothing kept for a second send",
                                                              slow == .gaveUp && took < 1.2 && perDay().isEmpty && Usage.report().totals.isEmpty && usagePoints(data) == 2)
                                                        // 8. At most 14 days are kept.
                                                        for i in 0..<20 { clock = Date().addingTimeInterval(Double(-i) * 86400); Usage.opened("smart") }
                                                        let kept = perDay()
                                                        clock = Date()
                                                        check("at most 14 days kept, the newest", kept.count == Usage.keepDays && kept[Usage.today] != nil)
                                                        finish()
                                                    }
                                                }
                                            } }
                                        }
                                    }
                                } }
                            } }
                        }
                    }
                } }
            } }.resume()
        }
    }
}

/// `--selftest usage-quit <base URL> <how> <out>` (07/12/2026): the report a run owes, sent by a real quit of the app.
/// It sets up a counted run against `node backend/update-dev-server.mjs <port>` (own settings suite, so neither this
/// Mac's counts nor update.tidymint.app are touched), then quits the way `how` says and writes nothing more: the
/// script that started it looks at what the server received, how long the quit took and what is left in the suite.
/// how: menu (terminate from the run loop, as the Quit items do), main-queue (terminate from a main-queue block, as
/// after loading settings), external (waits for a quit from outside, as the Dock or a log out sends), slow (the
/// server answers 2 seconds late), offline (nothing listens), window (slow, with a window on screen: is it gone
/// while the quit waits?), logout (as external, for a log out, restart or shut down done by hand: the app writes what
/// the quit sent and how long it took to the out file, so it can be read after logging back in), cleanup (forgets the suite).
@MainActor
enum UsageQuitTest {
    static let suite = "tidymint.selftest.usagequit"
    private static var window: NSWindow?
    /// This app's ordinary windows that are on screen now.
    nonisolated static func onScreen() -> Int {
        let pid = ProcessInfo.processInfo.processIdentifier
        let list = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as? [[String: Any]] ?? []
        return list.filter { ($0[kCGWindowOwnerPID as String] as? Int32) == pid && ($0[kCGWindowLayer as String] as? Int) == 0 }.count
    }
    /// Called from `applicationWillTerminate` after the owed report: only a self-test run writes it down.
    static func note(_ r: Usage.Quit, _ took: TimeInterval) {
        guard isDevBuild, !SelfTest.out.isEmpty else { return }
        SelfTest.say("quit sent \(r) in \(Int(took * 1000)) ms at \(Date().timeIntervalSince1970)")
    }
    static func run(_ base: URL, _ how: String) {
        UserDefaults().removePersistentDomain(forName: suite)
        if how == "cleanup" { SelfTest.say("suite forgotten"); exit(0) }
        guard let d = UserDefaults(suiteName: suite) else { SelfTest.say("FAIL settings suite"); exit(1) }
        Usage.test = (d, how == "offline" ? URL(string: "http://127.0.0.1:1")! : base, { Date() })
        d.set(Date().addingTimeInterval(-10 * 86400), forKey: "firstOpenDate")
        func post(_ path: String, _ then: @escaping () -> Void) {
            var r = URLRequest(url: base.appendingPathComponent(path)); r.httpMethod = "POST"
            URLSession.shared.dataTask(with: r) { _, _, _ in DispatchQueue.main.async { then() } }.resume()
        }
        let out = SelfTest.out
        func quit() {
            SelfTest.say("t0 \(Date().timeIntervalSince1970)")
            switch how {
            case "external": SelfTest.say("waiting for a quit from outside")
            case "logout":
                SelfTest.say("waiting for a log out, restart or shut down")
                NSWorkspace.shared.notificationCenter.addObserver(forName: NSWorkspace.willPowerOffNotification, object: nil, queue: .main) { _ in
                    SelfTest.say("power off notice \(Date().timeIntervalSince1970)")
                }
            case "main-queue": DispatchQueue.main.async { NSApp.terminate(nil) }
            default: RunLoop.main.perform { MainActor.assumeIsolated { NSApp.terminate(nil) } }
            }
        }
        post("fake/reset") {
            Usage.newRun(); Usage.count("opens")
            Usage.checked { early in DispatchQueue.main.async {
                Usage.count("undo"); Usage.settle()                 // counted after the check: must travel with the quit
                SelfTest.say("pid \(ProcessInfo.processInfo.processIdentifier)")
                SelfTest.say("armed: sent with the check \(early), owed \(Usage.owed)")
                guard how == "slow" || how == "window" else { quit(); return }
                post("fake/slow") {
                    guard how == "window" else { quit(); return }
                    let w = NSWindow(contentRect: NSRect(x: 80, y: 80, width: 320, height: 160), styleMask: [.titled], backing: .buffered, defer: false)
                    w.title = "Tidymint self-test"; w.isReleasedWhenClosed = false; w.orderFrontRegardless(); window = w
                    DispatchQueue.main.asyncAfter(deadline: .now() + 0.8) {
                        let before = onScreen()
                        Thread.detachNewThread {
                            Thread.sleep(forTimeInterval: 0.7)
                            try? "windows on screen before the quit \(before), 0.7 s into it \(onScreen())".write(toFile: out + ".windows", atomically: true, encoding: .utf8)
                        }
                        quit()
                    }
                }
            } }
        }
    }
}
