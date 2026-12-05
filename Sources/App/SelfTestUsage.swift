import AppKit

/// `--selftest usage-days <base URL> <out>` (04/12/2026): the usage counts kept by day, what the update check adds,
/// what one report carries, that a report the server refuses is kept for the next one, and what the update Worker
/// writes from it. Runs against `node backend/update-dev-server.mjs <port>` with its own settings suite and clock, so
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
        check("day 2 more: scans by page, found sizes, 2 window minutes, 1 refused, 1 Finder error",
              days[day2]?["m"] == ["scan_dupes": 1, "scan_cleanup": 2, "found_lt1": 1, "found_1_10": 2, "found_gt10": 1,
                                   "win_min": 2, "refused": 1, "finder_err": 1] && refused.1 == 1 && { if case .failed = finder { return true }; return false }())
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

        call("fake/reset", post: true) { _ in
            URLSession.shared.dataTask(with: url) { _, _, _ in DispatchQueue.main.async {
                // 3. The server refuses the report: everything is kept for the next one.
                call("fake/fail", post: true) { _ in
                    Usage.checked { sent in DispatchQueue.main.async {
                        check("refused report says so", !sent)
                        Usage.settle()
                        check("refused report: counts kept", perDay() == days && Usage.report().totals == totals)
                        // 4. It goes through: nothing left on the Mac, and the Worker wrote what was sent.
                        Usage.checked { sent in DispatchQueue.main.async {
                            check("report sent", sent)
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
                                      && m2.count == 15 && m2[at(Usage.moreKeys, "scan_cleanup")] == 2 && m2[at(Usage.moreKeys, "found_1_10")] == 2
                                      && m2[at(Usage.moreKeys, "win_min")] == 2 && m2[at(Usage.moreKeys, "finder_err")] == 1)
                                // 5. At most 14 days are kept.
                                for i in 0..<20 { clock = Date().addingTimeInterval(Double(-i) * 86400); Usage.opened("smart") }
                                let kept = perDay()
                                clock = Date()
                                check("at most 14 days kept, the newest", kept.count == Usage.keepDays && kept[Usage.today] != nil)
                                finish()
                            }
                        } }
                    } }
                }
            } }.resume()
        }
    }
}
