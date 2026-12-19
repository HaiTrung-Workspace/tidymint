import AppKit
import SwiftUI

/// Dev build only. Self-tests for the buttons that move a person's files (feature map, section 9, level 1).
/// Each test makes its own files inside a folder whose path holds "tidymint-test", calls the same VM function the
/// button calls, answers its alerts the way a person would (and checks what they said), then checks the files, what
/// the page shows, the Trash size, and Undo through the Undo button's own function. Nothing else is touched: a test
/// item briefly sits in the Trash and Undo puts it back; anything left behind is listed at the end.
@MainActor
enum CleanTest {
    static var pass = 0, fail = 0, skipped = 0
    static func ok(_ c: Bool, _ what: String) {
        if c { pass += 1 } else { fail += 1 }
        SelfTest.say("\(c ? "PASS" : "FAIL") \(what)")
    }
    static func say(_ s: String) { SelfTest.say(s) }
    static func finish() {
        timer?.invalidate(); timer = nil
        say("RESULT \(pass) passed, \(fail) failed, \(skipped) skipped"); say("done"); exit(0)
    }
    static func guardFolder(_ dir: URL) -> Bool {
        guard dir.path.contains("tidymint-test") else { say("refused: the test folder must have tidymint-test in its path"); say("done"); exit(0) }
        return true
    }

    // MARK: alerts

    /// Queue of answers: the next app-modal alert gets a click on the first button whose title is one of these
    /// (English or Vietnamese). An alert that has none of them is aborted, which every caller reads as Cancel.
    static var answers: [[String]] = []
    static var alertTexts: [String] = []
    static var timer: Timer?
    static func answer(_ titles: String...) {
        answers.append(titles)
        guard timer == nil else { return }
        let tm = Timer(timeInterval: 0.2, repeats: true) { _ in MainActor.assumeIsolated { tick() } }
        RunLoop.main.add(tm, forMode: .common)   // .common includes the modal panel mode NSAlert.runModal runs in
        timer = tm
    }
    static func tick() {
        guard let w = NSApp.modalWindow, let v = w.contentView else { return }
        var texts: [String] = [], buttons: [NSButton] = []
        func walk(_ x: NSView) {
            if let b = x as? NSButton, !b.title.isEmpty { buttons.append(b) }
            else if let f = x as? NSTextField, !f.stringValue.isEmpty { texts.append(f.stringValue) }
            x.subviews.forEach(walk)
        }
        walk(v)
        let text = texts.joined(separator: " | ")
        guard let want = answers.first, let b = buttons.first(where: { want.contains($0.title) }) else {
            say("alert with no queued answer, aborted: \(text) [\(buttons.map(\.title).joined(separator: ", "))]")
            alertTexts.append(text); NSApp.abortModal(); return
        }
        answers.removeFirst(); alertTexts.append(text)
        say("   alert: \(text) -> \(b.title)")
        b.performClick(nil)
    }
    /// True when every queued answer was used (the alerts the test expected did show); clears what is left.
    static func allAnswered() -> Bool { let e = answers.isEmpty; answers = []; return e }

    // MARK: helpers

    /// The Trash size as the Trash page shows it, read again now.
    static func trashNow(_ vm: VM) async -> Int64 {
        await withCheckedContinuation { c in vm.refreshTrash { c.resume(returning: vm.trashSize) } }
    }
    static func wait(_ seconds: Double = 20, until: () -> Bool) async {
        let end = Date().addingTimeInterval(seconds)
        while !until() && Date() < end { try? await Task.sleep(nanoseconds: 200_000_000) }
    }
    /// A copy without Full Disk Access cannot list ~/.Trash: the Trash size then reads 0 and says nothing.
    static var trashReadable: Bool { (try? FileManager.default.contentsOfDirectory(atPath: Scanner.trashURL.path)) != nil }
    /// A check on the Trash size: run only when this copy can read the Trash, otherwise counted as skipped.
    static func okTrash(_ c: Bool, _ what: String) {
        if trashReadable { ok(c, what) } else { skipped += 1; say("SKIP \(what): this copy cannot read the Trash (no Full Disk Access)") }
    }
    /// Where the last clean put each item, from its Undo record. Known paths can be checked without listing the Trash.
    static var moved: Set<String> = []
    static func checkInTrash(_ vm: VM, _ n: Int, _ tag: String) {
        let to = vm.undoable?.entries.map(\.to) ?? []
        moved.formUnion(to)
        let there = to.filter { FileManager.default.fileExists(atPath: $0) && $0.hasPrefix(Scanner.trashURL.path + "/") }
        ok(to.count == n && there.count == n, "\(tag): the \(n) moved item(s) sit in the Trash, not deleted (\(there.count) of \(to.count) found there)")
    }
    /// Items this test moved that are still in the Trash (Undo did not put them back).
    static func leftInTrash() -> [String] { moved.filter { FileManager.default.fileExists(atPath: $0) }.sorted() }
    static func randomData(_ n: Int) -> Data { Data((0..<n).map { _ in UInt8.random(in: 0...255) }) }

    // MARK: Duplicates, "Move to Trash" (VM.cleanDupes)

    /// dupes-clean <test folder> <out>
    static func dupes(_ dir: URL) {
        guard guardFolder(dir) else { return }
        let vm = sharedVM
        Task { @MainActor in
            let fm = FileManager.default
            let d = dir.appendingPathComponent("dupes")
            try? fm.createDirectory(at: d, withIntermediateDirectories: true)
            let sz: Int64 = 2_000_000
            let data = randomData(Int(sz))
            let files = ["a", "b", "c"].map { d.appendingPathComponent("tmtest-dup-\($0).bin") }
            for f in files { try? data.write(to: f) }
            // The group as the scan builds it: same items, ordered by the same keep rule.
            @MainActor func setGroup() {
                vm.dupes = [DupGroup(size: sz, items: Dupes.arrange(files.map { CleanItem(url: $0, size: sz, selected: false, date: Date()) }, rule: Prefs.crossKeep))]
                vm.doneInfo = nil; vm.dupMsg = ""
            }
            @MainActor func here() -> Int { files.filter { fm.fileExists(atPath: $0.path) }.count }
            /// `banner`: Undo through the result card's own button (`undoFromBanner`), the way people undo on this page.
            /// `fromTrash`: Undo from the Trash page's "Last clean" row, after the person went there from this page.
            @MainActor func undo(_ n: Int, _ tag: String, trashBase: Int64, banner: Bool = false, ticks: [Bool]? = nil, fromTrash: Bool = false) async {
                answer("Put Back", "Trả về chỗ cũ")
                if fromTrash { vm.page = .trash }
                if banner { vm.undoFromBanner() } else { vm.undoLast() }
                ok(allAnswered(), "\(tag) undo: the Undo alert was shown")
                ok(alertTexts.last?.contains(fmt(Int64(n) * sz)) == true, "\(tag) undo: the alert says \(n) items, \(fmt(Int64(n) * sz))")
                ok(here() == 3, "\(tag) undo: all 3 files are back (\(here()))")
                ok(vm.lastResult.contains(t("Put back \(plural(n, "item"))", "Đã trả về \(n) mục")), "\(tag) undo: the page says \(n) put back: \(vm.lastResult)")
                ok(vm.undoable == nil, "\(tag) undo: nothing left to undo")
                let tb = await trashNow(vm)
                okTrash(abs(tb - trashBase) < 200_000, "\(tag) undo: the Trash size is back (\(tb - trashBase) bytes from before)")
                // Found by this test 01/12/2026: the list stayed empty after Undo although the files were back.
                let g = vm.dupes.first { $0.items.contains { files.contains($0.url) } }
                ok(g?.items.count == 3, "\(tag) undo: the Duplicates list shows the group again with its 3 copies (\(g?.items.count ?? 0))")
                if banner {
                    // Found on Ultra 02/12/2026: the card's Undo scanned the whole page again (about 45 s of an empty
                    // list on a real Mac) and the new scan ticked every extra copy again, the person's own choice lost.
                    ok(!vm.dupBusy, "\(tag) undo: the card's Undo does not scan the page again (scanning: \(vm.dupBusy))")
                    if let ticks { ok(g?.items.map(\.selected) == ticks, "\(tag) undo: the ticks are as before the clean \(ticks) (now \(g?.items.map(\.selected) ?? []))") }
                    ok(vm.doneInfo == nil, "\(tag) undo: the result card closed")
                }
                if fromTrash {
                    // Found on Ultra 02/12/2026: after Undo on the Trash page the Duplicates page still said "2 items moved
                    // to the Trash" although they were back. The card goes, and the page says what Undo put back instead.
                    ok(vm.doneInfo == nil, "\(tag) undo from the Trash page: the Duplicates result card closed")
                    ok(vm.undoNote?.page == .dupes, "\(tag) undo from the Trash page: the Duplicates page says what came back (note on \(String(describing: vm.undoNote?.page)))")
                    vm.page = .dupes
                }
            }
            let base = await trashNow(vm)
            say("Trash before: \(fmt(base))\(trashReadable ? "" : " (this copy cannot read the Trash: no Full Disk Access)")")

            // 1. Cancel: nothing moves.
            setGroup(); vm.dupAutoSelect(all: true)
            ok(vm.dupes[0].items.filter(\.selected).count == 2 && !vm.dupes[0].items[0].selected, "1: the automatic pick ticks the 2 extra copies, not the kept one")
            answer("Cancel", "Huỷ"); vm.cleanDupes()
            ok(allAnswered(), "1 cancel: the alert was shown")
            ok(alertTexts.last?.contains(t("Move 2 duplicates (\(fmt(2 * sz)))", "Chuyển 2 file trùng (\(fmt(2 * sz)))")) == true, "1 cancel: the alert says 2 duplicates, \(fmt(2 * sz))")
            ok(here() == 3, "1 cancel: all 3 files are still there")
            ok(vm.dupes.count == 1 && vm.dupes[0].items.count == 3 && vm.doneInfo == nil, "1 cancel: the list is unchanged, no result card")

            // 2. Delete now, automatic pick.
            setGroup(); vm.dupAutoSelect(all: true)
            let kept = vm.dupes[0].items[0].url
            let ticks2 = vm.dupes[0].items.map(\.selected)
            answer("Delete now", "Xoá luôn"); vm.cleanDupes()
            ok(allAnswered(), "2: the alert was shown")
            ok(here() == 1 && fm.fileExists(atPath: kept.path), "2: the 2 extra copies went, the kept copy \(kept.lastPathComponent) stayed")
            let di = vm.doneInfo
            ok(di?.page == .dupes && di?.count == 2 && di?.size == 2 * sz && di?.fail == 0, "2: the result card says 2 items, \(fmt(2 * sz)), 0 failed (\(di.map { "\($0.count) \(fmt($0.size)) \($0.fail)" } ?? "none"))")
            ok(vm.dupes.isEmpty, "2: the group left the list (one copy left)")
            let t2 = await trashNow(vm)
            checkInTrash(vm, 2, "2")
            okTrash(t2 - base >= 2 * sz && t2 - base < 2 * sz + 200_000, "2: the Trash grew by \(fmt(2 * sz)) (grew \(t2 - base) bytes)")
            await undo(2, "2", trashBase: base, banner: true, ticks: ticks2)

            // 3. Every copy ticked by hand: one is still kept.
            setGroup()
            for j in vm.dupes[0].items.indices { vm.dupes[0].items[j].selected = true }
            let keep3 = vm.dupes[0].items[0].url
            answer("Delete now", "Xoá luôn"); vm.cleanDupes()
            ok(allAnswered() && alertTexts.last?.contains(t("Move 2 duplicates", "Chuyển 2 file trùng")) == true, "3: all 3 ticked, the alert still counts 2")
            ok(here() == 1 && fm.fileExists(atPath: keep3.path), "3: one copy is always kept")
            ok(vm.doneInfo?.count == 2, "3: the result card says 2 items")
            checkInTrash(vm, 2, "3")
            await undo(2, "3", trashBase: base, fromTrash: true)

            // 4. The copy to keep is gone since the scan: nothing moves.
            setGroup(); vm.dupAutoSelect(all: true)
            let keep4 = vm.dupes[0].items[0].url, aside = d.appendingPathComponent("aside.bin")
            try? fm.moveItem(at: keep4, to: aside)
            answer("Delete now", "Xoá luôn"); vm.cleanDupes()
            ok(allAnswered(), "4: the alert was shown")
            ok(here() == 2, "4: the kept copy is gone, so neither extra copy moved (\(here()) of 2 still there)")
            ok(vm.dupMsg.contains(t("Skipped: the copy to keep is no longer there", "Bỏ qua: bản giữ lại không còn ở đó")), "4: the page says why: \(vm.dupMsg)")
            ok(vm.doneInfo == nil && vm.undoable == nil, "4: no result card, nothing to undo")
            try? fm.moveItem(at: aside, to: keep4)

            // 5. Check links, then delete: a copy a script uses is unticked, the rest goes.
            let oldProjects = Prefs.projectFolders
            let proj = d.appendingPathComponent("proj")
            try? fm.createDirectory(at: proj, withIntermediateDirectories: true)
            setGroup(); vm.dupAutoSelect(all: true)
            let used = vm.dupes[0].items[1].url, other = vm.dupes[0].items[2].url, keep5 = vm.dupes[0].items[0].url
            try? "cp \(used.lastPathComponent) out/\n".write(to: proj.appendingPathComponent("run.sh"), atomically: true, encoding: .utf8)
            Prefs.projectFolders = [proj.path]
            answer("Check links, then delete", "Kiểm tra rồi xoá")
            answer("Untick & delete the rest", "Bỏ tick, xoá phần còn lại")
            vm.cleanDupes()
            await wait { answers.isEmpty && !vm.refsBusy }
            ok(allAnswered(), "5: both alerts were shown (link check, then the files a script uses)")
            ok(alertTexts.last?.contains(used.lastPathComponent) == true && alertTexts.last?.contains("run.sh") == true, "5: the second alert names \(used.lastPathComponent) and run.sh")
            ok(fm.fileExists(atPath: used.path) && fm.fileExists(atPath: keep5.path) && !fm.fileExists(atPath: other.path), "5: the copy run.sh uses and the kept copy stayed, the other one went")
            ok(vm.doneInfo?.count == 1 && vm.doneInfo?.size == sz, "5: the result card says 1 item, \(fmt(sz))")
            checkInTrash(vm, 1, "5")
            let usedRow = vm.dupes.first?.items.first { $0.url == used }
            ok(usedRow?.selected == false && usedRow?.refStrong.isEmpty == false, "5: the list shows the used copy unticked and marked as used by a script")
            Prefs.projectFolders = oldProjects
            if vm.undoable != nil {
                answer("Put Back", "Trả về chỗ cũ"); vm.undoLast()
                ok(allAnswered() && here() == 3, "5 undo: all 3 files are back")
                ok(vm.dupes.first { $0.items.contains { files.contains($0.url) } }?.items.count == 3, "5 undo: the Duplicates list shows the group with its 3 copies again")
            } else { ok(false, "5: no Undo session") }

            // 6. A new, different file now sits where a moved copy was: Undo leaves the original in the Trash, and the
            // list must not show the new file as a duplicate (ticked, the next clean would move it). Review 03/12/2026, V1.
            setGroup(); vm.dupAutoSelect(all: true)
            let extra6 = vm.dupes[0].items.dropFirst().map(\.url)
            answer("Delete now", "Xoá luôn"); vm.cleanDupes()
            ok(allAnswered() && here() == 1, "6: the 2 extra copies went")
            let trash6 = vm.undoable?.entries ?? []
            moved.formUnion(trash6.map(\.to))
            let squat = extra6[0]
            try? randomData(Int(sz) + 5_000).write(to: squat)
            answer("Put Back", "Trả về chỗ cũ"); vm.undoLast()
            ok(allAnswered(), "6 undo: the Undo alert was shown")
            let g6 = vm.dupes.first { $0.items.contains { files.contains($0.url) } }
            ok(g6?.items.count == 2 && g6?.items.contains { $0.url == squat } == false, "6 undo: the group lists the kept copy and the copy that came back, not the new file at \(squat.lastPathComponent) (\(g6?.items.map(\.url.lastPathComponent) ?? []))")
            // As before: the new file goes, the original comes out of the Trash to its place.
            try? fm.removeItem(at: squat)
            if let e = trash6.first(where: { $0.from == squat.path }) { try? fm.moveItem(atPath: e.to, toPath: e.from) }
            ok(here() == 3, "6: the 3 test files are back for the next case (\(here()))")

            // 7. The first Undo brings nothing back (the folder is locked), the second one works: the card's Undo must still
            // rebuild the list with its ticks and start no scan (the kept list was dropped on the first try). Review, N1.
            // Copies of the same name sit in the Trash first, so the clean's copies land there renamed and the failed move
            // back is not handed to Finder (Finder would ask about the locked folder).
            setGroup(); vm.page = .dupes; vm.dupAutoSelect(all: true)
            let ticks7 = vm.dupes[0].items.map(\.selected)
            let decoyDir = d.appendingPathComponent("decoy")
            try? fm.createDirectory(at: decoyDir, withIntermediateDirectories: true)
            var decoys: [(inTrash: String, back: String)] = []
            for u in vm.dupes[0].items.dropFirst().map(\.url) {
                let x = decoyDir.appendingPathComponent(u.lastPathComponent)
                try? Data("decoy".utf8).write(to: x)
                var r: NSURL?
                if (try? fm.trashItem(at: x, resultingItemURL: &r)) != nil, let p = (r as URL?)?.path { decoys.append((p, x.path)) }
            }
            answer("Delete now", "Xoá luôn"); vm.cleanDupes()
            ok(allAnswered() && here() == 1, "7: the 2 extra copies went")
            let renamed = vm.undoable.map { $0.entries.count == 2 && $0.entries.allSatisfy { ($0.to as NSString).lastPathComponent != ($0.from as NSString).lastPathComponent } } ?? false
            ok(renamed, "7: both copies sit in the Trash under another name (\(vm.undoable?.entries.map { ($0.to as NSString).lastPathComponent } ?? []))")
            moved.formUnion(vm.undoable?.entries.map(\.to) ?? [])
            if renamed {
                try? fm.setAttributes([.posixPermissions: 0o555], ofItemAtPath: d.path)
                answer("Put Back", "Trả về chỗ cũ"); vm.undoFromBanner()
                try? fm.setAttributes([.posixPermissions: 0o755], ofItemAtPath: d.path)
                ok(allAnswered() && here() == 1 && vm.undoable?.entries.count == 2, "7 locked: nothing came back, Undo is still there (\(here()) files, \(vm.undoable?.entries.count ?? 0) to undo)")
                ok(vm.doneInfo != nil, "7 locked: the result card stays")
                answer("Put Back", "Trả về chỗ cũ"); vm.undoFromBanner()
                ok(allAnswered() && here() == 3, "7: all 3 files are back (\(here()))")
                ok(!vm.dupBusy, "7: the second Undo does not scan the page again (scanning: \(vm.dupBusy))")
                let g7 = vm.dupes.first { $0.items.contains { files.contains($0.url) } }
                ok(g7?.items.count == 3 && g7?.items.map(\.selected) == ticks7, "7: the group is back with its 3 copies and the ticks \(ticks7) (\(g7?.items.map(\.selected) ?? []))")
            }
            for x in decoys { try? fm.moveItem(atPath: x.inTrash, toPath: x.back) }
            ok(decoys.count == 2 && decoys.allSatisfy { !fm.fileExists(atPath: $0.inTrash) }, "7: the 2 decoys left the Trash")

            // 8. A group the clean did not touch keeps what the person changed after the clean. Review, N2.
            let other8 = ["x", "y"].map { d.appendingPathComponent("tmtest-dup2-\($0).bin") }
            let data2 = randomData(Int(sz))
            for f in other8 { try? data2.write(to: f) }
            @MainActor func group2() -> Int? { vm.dupes.firstIndex { $0.items.contains { $0.url == other8[0] } } }
            setGroup()
            vm.dupes.append(DupGroup(size: sz, items: other8.map { CleanItem(url: $0, size: sz, selected: false, date: Date()) }))
            vm.dupAutoSelect(all: true)
            if let j = group2() { for k in vm.dupes[j].items.indices { vm.dupes[j].items[k].selected = false } }
            answer("Delete now", "Xoá luôn"); vm.cleanDupes()
            ok(allAnswered() && here() == 1 && other8.allSatisfy { fm.fileExists(atPath: $0.path) }, "8: only the first group's 2 extra copies went")
            moved.formUnion(vm.undoable?.entries.map(\.to) ?? [])
            if let j = group2() { vm.dupes[j].items[1].selected = true }
            answer("Put Back", "Trả về chỗ cũ"); vm.undoLast()
            ok(allAnswered() && here() == 3, "8 undo: the 3 copies are back")
            let g8 = group2().map { vm.dupes[$0].items.map(\.selected) }
            ok(g8 == [false, true], "8 undo: the untouched group keeps the tick set after the clean (\(g8 ?? []))")

            let left = leftInTrash()
            ok(left.isEmpty, "nothing of this test is left in the Trash \(left)")
            try? fm.removeItem(at: d)
            finish()
        }
    }

    // MARK: shared steps

    static func makeFile(_ u: URL, _ n: Int) { try? FileManager.default.createDirectory(at: u.deletingLastPathComponent(), withIntermediateDirectories: true); try? randomData(n).write(to: u) }
    /// A folder holding one file of `n` bytes, as the scan lists cache folders.
    static func makeFolder(_ u: URL, _ n: Int) { makeFile(u.appendingPathComponent("data.bin"), n) }
    static func missing(_ urls: [URL]) -> [String] { urls.filter { !FileManager.default.fileExists(atPath: $0.path) }.map { SelfTest.short($0.path) } }
    static func present(_ urls: [URL]) -> [String] { urls.filter { FileManager.default.fileExists(atPath: $0.path) }.map { SelfTest.short($0.path) } }

    /// Undo through the Undo button's own function, then check the alert, the files, the page and the Trash size.
    static func undo(_ vm: VM, _ n: Int, _ size: Int64, _ tag: String, back: [URL], trashBase: Int64) async {
        answer("Put Back", "Trả về chỗ cũ"); vm.undoLast()
        ok(allAnswered(), "\(tag) undo: the Undo alert was shown")
        ok(alertTexts.last?.contains(t("\(plural(n, "item")) (\(fmt(size)))", "\(n) mục (\(fmt(size)))")) == true, "\(tag) undo: the alert says \(plural(n, "item")), \(fmt(size))")
        let miss = missing(back)
        ok(miss.isEmpty, "\(tag) undo: everything is back where it was\(miss.isEmpty ? "" : ", missing \(miss)")")
        ok(vm.lastResult.contains(t("Put back \(plural(n, "item"))", "Đã trả về \(n) mục")), "\(tag) undo: the page says \(n) put back: \(vm.lastResult)")
        ok(vm.undoable == nil, "\(tag) undo: nothing left to undo")
        let tb = await trashNow(vm)
        okTrash(abs(tb - trashBase) < 200_000, "\(tag) undo: the Trash size is back (\(tb - trashBase) bytes from before)")
    }
    static func end(_ d: URL) {
        let left = leftInTrash()
        ok(left.isEmpty, "nothing of this test is left in the Trash \(left)")
        try? FileManager.default.removeItem(at: d)
        finish()
    }

    // MARK: Clean Now and Junk Details, "Clean" (VM.cleanJunk), the 7 ordinary groups

    /// junk-clean <test folder> <out>. The list is built from test items only (no real scan), one ticked and one unticked
    /// item per group, so the clean can never reach a real cache, log or download. The two project groups have the `junk` test.
    static func junk(_ dir: URL) {
        guard guardFolder(dir) else { return }
        let vm = sharedVM
        Task { @MainActor in
            let d = dir.appendingPathComponent("junk")
            let sz: Int64 = 300_000
            let ids = ["usercache", "appcache", "logs", "dev", "xcode", "drafts", "downloads"]
            var on: [URL] = [], off: [URL] = []
            vm.cats = ids.map { id in
                let a = d.appendingPathComponent("\(id)/tmtest-junk-\(id)-on"), b = d.appendingPathComponent("\(id)/tmtest-junk-\(id)-off")
                // Downloads lists files, the other groups folders.
                if id == "downloads" { makeFile(a, Int(sz)); makeFile(b, Int(sz)) } else { makeFolder(a, Int(sz)); makeFolder(b, Int(sz)) }
                on.append(a); off.append(b)
                return Category(id: id, titleEN: id, titleVI: id, icon: "doc", descEN: "", descVI: "",
                                items: [CleanItem(url: a, size: sz, selected: true), CleanItem(url: b, size: sz, selected: false)])
            }
            vm.phase = .review; vm.lastResult = ""
            let ticked = vm.cats.flatMap { $0.items.filter(\.selected) }
            guard ticked.allSatisfy({ $0.url.path.hasPrefix(dir.path + "/") }) else { ok(false, "a ticked item is outside the test folder: stopped"); finish(); return }
            ok(vm.junkSelected == 7 * sz, "the Clean button shows \(fmt(7 * sz)) (\(fmt(vm.junkSelected)))")
            let base = await trashNow(vm)

            vm.cleanJunk()
            let gone = present(on)
            ok(gone.isEmpty, "the 7 ticked items, one per group, went\(gone.isEmpty ? "" : ", still there: \(gone)")")
            let lost = missing(off)
            ok(lost.isEmpty, "the 7 unticked items stayed\(lost.isEmpty ? "" : ", missing: \(lost)")")
            ok(vm.lastResult.contains(t("Moved 7 items (\(fmt(7 * sz)))", "Đã chuyển 7 mục (\(fmt(7 * sz)))")), "the page says 7 items, \(fmt(7 * sz)): \(vm.lastResult)")
            ok(vm.lastCount == 7 && vm.lastFreed == 7 * sz && vm.phase == .done, "the Done page shows 7 items, \(fmt(7 * sz)) freed")
            checkInTrash(vm, 7, "junk")
            let t1 = await trashNow(vm)
            okTrash(t1 - base >= 7 * sz && t1 - base < 7 * sz + 400_000, "the Trash grew by \(fmt(7 * sz)) (grew \(t1 - base) bytes)")
            // Undo from the Trash page, the way people get there from the Done page ("Open Trash").
            let page0 = vm.page; vm.page = .trash
            await undo(vm, 7, 7 * sz, "junk", back: on, trashBase: base)
            vm.page = page0
            // Found on Ultra 02/12/2026: after Undo on the Done page it still said "442 KB tidier" although it was back.
            ok(vm.lastFreed == 0 && vm.lastCount == 0, "junk undo: the Done page no longer says anything was freed (\(fmt(vm.lastFreed)), \(vm.lastCount) items)")
            // Review 03/12/2026, V2: Clean Now then said "Already tidy, nothing safe to clean right now" over the junk that
            // just came back. It goes back to its start, as its own Undo button does; Junk Details keeps "All done!" and what came back.
            ok(vm.smartPhase == .idle, "junk undo: Clean Now is back at its start, not \"Already tidy\" (\(vm.smartPhase))")
            ok(vm.phase == .done && vm.lastResult.contains(t("Put back", "Đã trả về")), "junk undo: Junk Details still shows what came back")
            end(d)
        }
    }

    // MARK: Clean by App, "Move to Trash" (VM.cleanApp)

    /// byapp-clean <test folder in the home folder> <out>. A rule of its own with a safe, a review and a locked section
    /// whose paths point into the test folder (rules take home-relative paths, so the folder must be in the home folder).
    static func byApp(_ dir: URL) {
        guard guardFolder(dir) else { return }
        let home = Scanner.home.path + "/"
        guard dir.path.hasPrefix(home) else { say("refused: rules take home-relative paths, put the test folder in the home folder"); say("done"); exit(0) }
        let vm = sharedVM
        Task { @MainActor in
            let rel = String(dir.path.dropFirst(home.count)) + "/byapp"
            let d = dir.appendingPathComponent("byapp")
            let a = d.appendingPathComponent("safe/tmtest-app-a"), b = d.appendingPathComponent("safe/tmtest-app-b")
            let r = d.appendingPathComponent("review/tmtest-app-r"), k = d.appendingPathComponent("locked/tmtest-app-k")
            makeFolder(a, 400_000); makeFolder(b, 300_000); makeFolder(r, 500_000); makeFolder(k, 200_000)
            let secs = [
                AppSection(id: "safe", titleEN: "Cache", titleVI: "Cache", paths: [rel + "/safe/*"], safety: .safe, whyEN: "", whyVI: "", dbGuard: false),
                AppSection(id: "review", titleEN: "Media", titleVI: "Media", paths: [rel + "/review/*"], safety: .review, whyEN: "", whyVI: "", dbGuard: false),
                AppSection(id: "locked", titleEN: "Data", titleVI: "Data", paths: [rel + "/locked/*"], safety: .locked, whyEN: "", whyVI: "", dbGuard: false)]
            @MainActor func report(_ id: String, _ bundle: String) -> AppReport {
                let rule = AppRule(id: id, nameEN: "TmTest", nameVI: "TmTest", bundleIDs: [bundle], marker: rel, sections: secs, noApp: true)
                var groups = rule.sections.map { AppGroup(id: $0.id, section: $0, rows: AppRules.rows($0)) }.filter { !$0.rows.isEmpty }
                // Tick everything, the locked row too: a locked section must never move, whatever is ticked.
                for g in groups.indices { for j in groups[g].rows.indices { groups[g].rows[j].selected = true } }
                return AppReport(rule: rule, groups: groups, running: false)
            }
            @MainActor func put(_ rep: AppReport) { vm.appReports.removeAll { $0.id.hasPrefix("tmtest") }; vm.appReports.insert(rep, at: 0); vm.doneInfo = nil }
            let all = [a, b, r, k]
            let base = await trashNow(vm)

            // 1. The app is open (this copy's own id): nothing moves.
            let running = report("tmtest-run", Bundle.main.bundleIdentifier ?? "")
            ok(running.groups.map(\.rows.count) == [2, 1, 1], "the rule's paths list the 4 test folders (\(running.groups.map(\.rows.count)))")
            put(running)
            answer("OK"); vm.cleanApp("tmtest-run")
            ok(allAnswered() && alertTexts.last?.contains(t("Quit TmTest first", "Tắt TmTest trước")) == true, "1: an open app gets 'Quit TmTest first'")
            ok(missing(all).isEmpty && vm.doneInfo == nil, "1: nothing moved, no result card")

            // 2. Cancel.
            let rep = report("tmtest-app", "com.tmtest.byapp")
            let want = rep.groups.filter { $0.section.safety != .locked }.flatMap(\.rows).reduce(Int64(0)) { $0 + $1.selSize }
            put(rep)
            answer("Cancel", "Huỷ"); vm.cleanApp("tmtest-app")
            ok(allAnswered(), "2 cancel: the alert was shown")
            ok(alertTexts.last?.contains(t("3 items (\(fmt(want)))", "3 mục (\(fmt(want)))")) == true, "2 cancel: the alert counts 3 items, \(fmt(want)), the locked one left out")
            ok(alertTexts.last?.contains(t("removed from this Mac", "sẽ mất trên máy này")) == true, "2 cancel: the alert warns about the review section")
            ok(missing(all).isEmpty && vm.doneInfo == nil, "2 cancel: nothing moved")

            // 3. Move to Trash.
            put(report("tmtest-app", "com.tmtest.byapp"))
            answer("Move to Trash", "Chuyển vào Thùng rác"); vm.cleanApp("tmtest-app")
            ok(allAnswered(), "3: the alert was shown")
            let still = present([a, b, r])
            ok(still.isEmpty, "3: the safe and review items went\(still.isEmpty ? "" : ", still there: \(still)")")
            ok(FileManager.default.fileExists(atPath: k.path), "3: the locked item stayed although it was ticked")
            let di = vm.doneInfo
            ok(di?.page == .byapp && di?.count == 3 && di?.size == want && di?.fail == 0, "3: the result card says 3 items, \(fmt(want)), 0 failed (\(di.map { "\($0.count) \(fmt($0.size)) \($0.fail)" } ?? "none"))")
            checkInTrash(vm, 3, "3")
            await wait { !vm.appReports.contains { $0.id == "tmtest-app" } }
            ok(!vm.appReports.contains { $0.id == "tmtest-app" }, "3: the app was measured again right after (a test rule is not in the rule list, so its row leaves)")
            let t3 = await trashNow(vm)
            okTrash(t3 - base >= want && t3 - base < want + 200_000, "3: the Trash grew by \(fmt(want)) (grew \(t3 - base) bytes)")
            await undo(vm, 3, want, "3", back: [a, b, r], trashBase: base)
            vm.appReports.removeAll { $0.id.hasPrefix("tmtest") }
            end(d)
        }
    }

    // MARK: Uninstaller, "Uninstall" (VM.uninstall)

    /// uninstall <test folder> <out>. A test app (an Info.plist and some data, no program) with two related items, one
    /// ticked. Nothing in /Applications is touched. The administrator branch (an app owned by root, moved by Finder after
    /// a password) is not run: the password is not the test's to type.
    static func uninstall(_ dir: URL) {
        guard guardFolder(dir) else { return }
        let vm = sharedVM
        Task { @MainActor in
            let fm = FileManager.default
            let d = dir.appendingPathComponent("uninstall")
            let app = d.appendingPathComponent("TmTest Uninstall.app")
            makeFile(app.appendingPathComponent("Contents/Resources/tmtest-blob"), 500_000)
            let plist: [String: Any] = ["CFBundleIdentifier": "com.tmtest.uninstall", "CFBundleName": "TmTest Uninstall", "CFBundlePackageType": "APPL"]
            (plist as NSDictionary).write(to: app.appendingPathComponent("Contents/Info.plist"), atomically: true)
            let rc = d.appendingPathComponent("tmtest-rel-cache"), rp = d.appendingPathComponent("tmtest-rel-prefs.plist")
            makeFolder(rc, 300_000); makeFile(rp, 4_000)
            @MainActor func entry(_ bundle: String) -> AppEntry {
                var e = AppEntry(url: app, name: "TmTest Uninstall", bundleID: bundle, size: Scanner.size(app), lastUsed: nil)
                e.related = [CleanItem(url: rc, size: Scanner.size(rc), selected: true), CleanItem(url: rp, size: Scanner.size(rp), selected: false)]
                return e
            }
            @MainActor func put(_ e: AppEntry) { vm.apps.removeAll { $0.name == "TmTest Uninstall" }; vm.apps.insert(e, at: 0); vm.doneInfo = nil; vm.appsMsg = "" }
            let base = await trashNow(vm)
            let e0 = entry("com.tmtest.uninstall")
            ok(!e0.needsAdmin, "the test app is the user's own (no administrator branch)")
            let total = e0.size + e0.related[0].size

            // 1. The app is running (this copy's own id): nothing moves.
            let run = entry(Bundle.main.bundleIdentifier ?? ""); put(run)
            answer("OK"); vm.uninstall(run.id)
            ok(allAnswered() && alertTexts.last?.contains(t("Quit TmTest Uninstall first", "Tắt TmTest Uninstall trước")) == true, "1: a running app gets 'Quit first'")
            ok(missing([app, rc, rp]).isEmpty, "1: nothing moved")

            // 2. Cancel.
            put(e0)
            answer("Cancel", "Huỷ"); vm.uninstall(e0.id)
            ok(allAnswered(), "2 cancel: the alert was shown")
            ok(alertTexts.last?.contains(t("The app and 1 related item (\(fmt(total)))", "App và 1 mục liên quan (\(fmt(total)))")) == true, "2 cancel: the alert says the app and 1 related item, \(fmt(total))")
            ok(missing([app, rc, rp]).isEmpty && vm.apps.contains { $0.id == e0.id }, "2 cancel: nothing moved, the app is still listed")

            // 3. Uninstall.
            let e = entry("com.tmtest.uninstall"); put(e)
            answer("Uninstall", "Gỡ"); vm.uninstall(e.id)
            ok(allAnswered(), "3: the alert was shown")
            await wait { !vm.appsMsg.isEmpty && !vm.apps.contains { $0.id == e.id } }
            ok(!fm.fileExists(atPath: app.path) && !fm.fileExists(atPath: rc.path), "3: the app and the ticked related item went")
            ok(fm.fileExists(atPath: rp.path), "3: the unticked related item stayed")
            ok(vm.appsMsg.contains(t("Uninstalled TmTest Uninstall and 1 related item (\(fmt(total)))", "Đã gỡ TmTest Uninstall và 1 mục liên quan (\(fmt(total)))")) && !vm.appsMsgErr, "3: the page says: \(vm.appsMsg)")
            ok(!vm.apps.contains { $0.id == e.id }, "3: the app left the list")
            let di = vm.doneInfo
            ok(di?.page == .apps && di?.count == 2 && di?.size == total && di?.fail == 0, "3: the result card says 2 items, \(fmt(total)) (\(di.map { "\($0.count) \(fmt($0.size)) \($0.fail)" } ?? "none"))")
            checkInTrash(vm, 2, "3")
            let t3 = await trashNow(vm)
            okTrash(t3 - base >= total && t3 - base < total + 200_000, "3: the Trash grew by \(fmt(total)) (grew \(t3 - base) bytes)")
            await undo(vm, 2, total, "3", back: [app, rc], trashBase: base)
            vm.apps.removeAll { $0.name == "TmTest Uninstall" }

            // 4. Removed outside Tidymint (Finder, sudo rm): the list drops it when the page opens again, even if it was
            // the selected app; an app still on disk stays (seen 02/12/2026: a deleted test app stayed listed).
            let goneApp = d.appendingPathComponent("TmTest Gone.app")
            makeFile(goneApp.appendingPathComponent("Contents/Resources/tmtest-blob"), 10_000)
            let ge = AppEntry(url: goneApp, name: "TmTest Gone", bundleID: "com.tmtest.gone", size: 10_000, lastUsed: nil)
            let stay = entry("com.tmtest.uninstall")
            let goneLeft = d.appendingPathComponent("tmtest-gone-leftover")
            makeFile(goneLeft, 1_000)
            vm.apps.insert(contentsOf: [ge, stay], at: 0); vm.leftovers.insert(CleanItem(url: goneLeft, size: 1_000, selected: false), at: 0)
            vm.selApp = ge.id
            try? fm.removeItem(at: goneApp); try? fm.removeItem(at: goneLeft)
            vm.pruneGoneApps()
            await wait(5) { !vm.apps.contains { $0.id == ge.id } }
            ok(!vm.apps.contains { $0.id == ge.id }, "4 gone: the app removed outside Tidymint left the list")
            ok(vm.selApp == nil, "4 gone: the detail pane closed (it showed that app)")
            ok(vm.apps.contains { $0.id == stay.id }, "4 gone: an app still on disk stays listed")
            ok(!vm.leftovers.contains { $0.url == goneLeft }, "4 gone: a leftover removed outside Tidymint left its list")
            vm.apps.removeAll { $0.name.hasPrefix("TmTest") }
            end(d)
        }
    }

    // MARK: Empty Trash (VM.emptyTrash): the alert and Cancel only

    /// emptytrash-cancel <test folder> <out>. Emptying for real empties the person's whole Trash (Finder has no fake
    /// Trash to point at), so it is never run. This checks what can be checked safely: the alert shows the numbers of
    /// the Trash page, and Cancel leaves the Trash as it was (a test file put there first is still there).
    static func emptyTrashCancel(_ dir: URL) {
        guard guardFolder(dir) else { return }
        let vm = sharedVM
        Task { @MainActor in
            let fm = FileManager.default
            let d = dir.appendingPathComponent("emptytrash")
            let f = d.appendingPathComponent("tmtest-empty-probe.bin")
            makeFile(f, 100_000)
            _ = vm.trash([f], label: "tmtest")
            checkInTrash(vm, 1, "probe")
            let probe = vm.undoable?.entries.first?.to ?? ""
            _ = await trashNow(vm)
            let count = vm.trashCount, size = vm.trashSize
            // Only Cancel is ever queued here; an alert without it is aborted, which reads as Cancel too.
            guard answers.isEmpty else { ok(false, "answers were queued before Empty Trash: stopped"); finish(); return }
            answer("Cancel", "Huỷ"); vm.emptyTrash()
            ok(allAnswered(), "the Empty Trash alert was shown")
            ok(alertTexts.last?.contains(t("\(plural(count, "item")), \(fmt(size))", "\(count) mục, \(fmt(size))")) == true, "the alert shows the Trash page's numbers: \(plural(count, "item")), \(fmt(size))\(trashReadable ? "" : " (this copy cannot read the Trash, so they read 0)")")
            try? await Task.sleep(nanoseconds: 3_000_000_000)
            ok(!probe.isEmpty && fm.fileExists(atPath: probe), "Cancel: the probe file is still in the Trash 3 s later (Finder was not asked to empty)")
            _ = await trashNow(vm)
            okTrash(vm.trashCount == count && vm.trashSize == size, "Cancel: the Trash page numbers are unchanged")
            await undo(vm, 1, vm.undoable?.size ?? 0, "probe", back: [f], trashBase: size - (vm.undoable?.size ?? 0))
            end(d)
        }
    }

    /// emptytrash-after <test folder> <out>: gives `afterEmptyTrash` each answer Finder can give to Empty Trash and checks
    /// the alerts, the note on the Trash page and Undo. Finder is never asked to empty anything: a probe file sits in the
    /// Trash the whole time, so "Finder said done" must read as "Finder did not empty everything" and keep Undo.
    static func emptyTrashAfter(_ dir: URL) {
        guard guardFolder(dir) else { return }
        let vm = sharedVM
        Task { @MainActor in
            let fm = FileManager.default
            let d = dir.appendingPathComponent("emptytrash-after")
            let f = d.appendingPathComponent("tmtest-empty-after.bin")
            makeFile(f, 100_000)
            _ = vm.trash([f], label: "tmtest")
            checkInTrash(vm, 1, "probe")
            let probe = vm.undoable?.entries.first?.to ?? ""
            let session = vm.undoable?.date
            let base = await trashNow(vm)
            guard answers.isEmpty else { ok(false, "answers were queued before the test: stopped"); finish(); return }
            vm.trashLeftNote = nil
            // A "Put back" note from an earlier Undo: only "Finder said done" may close it (seen 02/12/2026 on Ultra:
            // "Put back 1 item" stayed under "The Trash is empty").
            let note = (page: Page.apps, text: "tmtest put back note")
            vm.undoNote = note
            @MainActor func kept(_ tag: String) {
                ok(vm.undoable?.date == session && session != nil, "\(tag): Undo is still there")
                if !tag.hasPrefix("5") { ok(vm.undoNote?.text == note.text, "\(tag): the earlier Put back note stays") }
                ok(!probe.isEmpty && fm.fileExists(atPath: probe), "\(tag): the probe file is still in the Trash")
            }

            // 1. The person cancelled Finder's own confirmation: nothing to say.
            var n = alertTexts.count
            vm.afterEmptyTrash(.cancelled, before: base)
            ok(alertTexts.count == n && vm.trashLeftNote == nil, "1 cancelled: no alert, no note")
            kept("1 cancelled")

            // 2. Automation not allowed: an alert says where to allow it.
            answer("OK"); vm.afterEmptyTrash(.notAllowed, before: base)
            ok(allAnswered() && alertTexts.last?.contains(t("Automation", "Tự động hoá")) == true, "2 not allowed: the alert says to allow Automation: \(alertTexts.last ?? "")")
            ok(vm.trashLeftNote == nil, "2 not allowed: no note on the Trash page")
            kept("2 not allowed")

            // 3. Finder took longer than the Apple event timeout: a note, no alert.
            n = alertTexts.count
            vm.afterEmptyTrash(.failed("error -1712"), before: base)
            ok(alertTexts.count == n, "3 timeout: no alert")
            ok(vm.trashLeftNote?.contains(t("Finder is still emptying", "Finder vẫn đang đổ")) == true, "3 timeout: the Trash page says Finder is still emptying: \(vm.trashLeftNote ?? "nil")")
            kept("3 timeout")

            // 4. Another error: an alert with Finder's own message.
            answer("OK"); vm.afterEmptyTrash(.failed("tmtest-error-42"), before: base)
            ok(allAnswered() && alertTexts.last?.contains("tmtest-error-42") == true, "4 failed: the alert shows Finder's message: \(alertTexts.last ?? "")")
            kept("4 failed")

            // 5. Finder said done but the probe is still there: the page must say so and keep Undo. A copy that cannot
            // read the Trash counts it as empty, so this case needs Full Disk Access.
            if trashReadable {
                vm.trashLeftNote = nil
                vm.afterEmptyTrash(.ok(""), before: base)
                ok(vm.undoNote == nil, "5 done: the earlier Put back note is closed")
                await wait(10) { vm.trashLeftNote != nil }
                ok(vm.trashLeftNote?.contains(t("Finder did not empty everything", "Finder chưa đổ hết")) == true, "5 done but not empty: the Trash page says what is left: \(vm.trashLeftNote ?? "nil")")
                kept("5 done but not empty")
            } else {
                skipped += 1; say("SKIP 5 done but not empty: this copy cannot read the Trash (no Full Disk Access)")
                // Without Full Disk Access the Trash reads as empty, so 2 s after "done" the page drops Undo. Check what
                // "done" does at once, then put the probe back straight away (Undo below is synchronous, well within 2 s).
                vm.afterEmptyTrash(.ok(""), before: base)
                ok(vm.undoNote == nil, "5 done: the earlier Put back note is closed")
                ok(vm.trashLeftNote == nil, "5 done: no note about what is left yet")
            }

            // 6. Demo mode (sample Trash numbers): Empty Trash asks nothing and empties nothing. Until the 1.0.6 review
            // the question showed the sample numbers and a yes emptied this Mac's real Trash. Cancel is queued, so a
            // build without the guard shows the question here and gets Cancel: nothing is emptied either way.
            answer("Cancel", "Huỷ")
            n = alertTexts.count
            Demo.active = true
            vm.emptyTrash()
            Demo.active = false
            try? await Task.sleep(nanoseconds: 600_000_000)
            ok(alertTexts.count == n, "6 demo mode: Empty Trash shows no question and empties nothing\(alertTexts.count == n ? "" : ": " + (alertTexts.last ?? ""))")
            _ = allAnswered()
            ok(!probe.isEmpty && fm.fileExists(atPath: probe), "6 demo mode: the probe file is still in the Trash")

            vm.trashLeftNote = nil
            await undo(vm, 1, vm.undoable?.size ?? 0, "probe", back: [f], trashBase: base - (vm.undoable?.size ?? 0))
            end(d)
        }
    }

    // MARK: What macOS lets the app read (DiskAccess, Unread), macOS 27.3 folder-by-folder access

    /// diskaccess <test folder> <out>. A stand-in for macOS answers each protected folder (listed, refused, not there),
    /// so every mix can be checked on a Mac that cannot produce it; then the real answers of this copy are read once.
    /// Found reading the code on 08/12/2026: one folder that opened was taken as full access, a refused folder read as
    /// empty with no trace, and an unreadable Trash was called empty. Nothing is moved; the test folder is its own.
    static func diskAccess(_ dir: URL) {
        guard guardFolder(dir) else { return }
        let vm = sharedVM
        Task { @MainActor in
            let fm = FileManager.default
            let real = DiskAccess.read
            let all = DiskAccess.probes.map(\.path)
            /// The level the app would see when macOS answers each folder this way (folders left out are not there).
            @MainActor func look(_ answers: [String: Bool]) { DiskAccess.read = { answers[$0] }; vm.checkFullDiskAccess() }
            func every(_ v: Bool, but: [String: Bool] = [:]) -> [String: Bool] {
                var m = Dictionary(uniqueKeysWithValues: all.map { ($0, v) }); but.forEach { m[$0.key] = $0.value }; return m
            }

            // 1. All or nothing, as on macOS up to 27.2.
            look(every(false))
            ok(vm.diskAccess == .none && !vm.fullDiskAccess && Scanner.limited && Usage.fullDisk == false, "1 every folder refused: off (level \(vm.diskAccess))")
            ok(vm.refusedFolders.count == all.count && vm.accessWarning != nil, "1 every folder refused: all \(all.count) named, the reminder shows")
            look(every(true))
            ok(vm.diskAccess == .full && vm.fullDiskAccess && !Scanner.limited && Usage.fullDisk == true, "1 every folder listed: on (level \(vm.diskAccess))")
            ok(vm.accessWarning == nil && vm.accessShort.isEmpty && vm.refusedFolders.isEmpty, "1 every folder listed: no reminder, nothing named")

            // 2. macOS 27.3: the person allowed Safari only.
            look(every(false, but: ["Library/Safari": true]))
            ok(vm.diskAccess == .partial, "2 Safari only: part of the access, not all of it (level \(vm.diskAccess))")
            ok(!vm.fullDiskAccess && Scanner.limited, "2 Safari only: the reminder stays and the Photos and Music libraries stay out")
            ok(Usage.fullDisk == false, "2 Safari only: the usage report does not say Full Disk Access is on")
            let mail = t("Mail", "Mail"), trash = t("Trash", "Thùng rác")
            ok(vm.refusedFolders.contains(mail) && vm.refusedFolders.contains(trash) && !vm.refusedFolders.contains("Safari"),
               "2 Safari only: the refused folders are named, Safari is not (\(vm.refusedFolders))")
            ok(vm.accessWarning?.contains(mail) == true && vm.accessShort.contains(mail), "2 Safari only: the reminder and the Settings row name what is left out")

            // 3. Everything but the Trash.
            look(every(true, but: [".Trash": false]))
            ok(vm.diskAccess == .partial && vm.refusedFolders == [trash], "3 all but the Trash: part of the access, the Trash named (\(vm.refusedFolders))")

            // 4. Folders that are not there prove nothing.
            look([:])
            ok(vm.diskAccess == .full && vm.accessWarning == nil, "4 no protected folder exists: no reminder (level \(vm.diskAccess))")
            look(["Library/Safari": true])
            ok(vm.diskAccess == .full, "4 only Safari exists and opens: on (level \(vm.diskAccess))")
            look([".Trash": false])
            ok(vm.diskAccess == .none, "4 only the Trash exists and is refused: off (level \(vm.diskAccess))")

            // 5. Which errors count as a refusal.
            func err(_ domain: String, _ code: Int, under: NSError? = nil) -> NSError { NSError(domain: domain, code: code, userInfo: under.map { [NSUnderlyingErrorKey: $0] } ?? [:]) }
            ok(Unread.refused(err(NSCocoaErrorDomain, NSFileReadNoPermissionError)), "5 Cocoa 257 is a refusal")
            ok(Unread.refused(err(NSPOSIXErrorDomain, Int(EPERM))) && Unread.refused(err(NSPOSIXErrorDomain, Int(EACCES))), "5 POSIX EPERM and EACCES are refusals")
            ok(Unread.refused(err(NSCocoaErrorDomain, 256, under: err(NSPOSIXErrorDomain, Int(EPERM)))), "5 a wrapped EPERM is a refusal")
            ok(!Unread.refused(err(NSCocoaErrorDomain, NSFileReadNoSuchFileError)) && !Unread.refused(err(NSPOSIXErrorDomain, Int(ENOENT))), "5 a folder that is not there is not a refusal")

            // 6. A folder that really refuses (mode 000, made here) is remembered; a missing one is not.
            let d = dir.appendingPathComponent("diskaccess")
            let open = d.appendingPathComponent("open"), shut = d.appendingPathComponent("shut")
            makeFolder(open, 40_000); makeFolder(shut, 40_000)
            try? fm.setAttributes([.posixPermissions: 0o000], ofItemAtPath: shut.path)
            Unread.reset()
            ok(Scanner.children(d.appendingPathComponent("not-there")).isEmpty && Unread.count == 0, "6 missing folder: empty list, nothing remembered")
            ok(Scanner.children(open).count == 1 && Unread.count == 0, "6 readable folder: listed, nothing remembered")
            ok(Scanner.children(shut).isEmpty && Unread.all == [shut.path], "6 refused folder: empty list, and remembered (\(Unread.all.map(SelfTest.short)))")
            Unread.reset()
            let size = Scanner.size(d)
            // The walk names the folder by its resolved path (/private/var for /var), so compare the end of it.
            ok(size > 0 && Unread.count == 1 && Unread.all.first?.hasSuffix("/diskaccess/shut") == true, "6 size of the parent: counts what it can (\(size)), remembers the refused folder (\(Unread.all.map(SelfTest.short)))")
            Unread.reset()
            ok(Unread.count == 0, "6 the list starts empty again for the next scan")
            try? fm.setAttributes([.posixPermissions: 0o755], ofItemAtPath: shut.path)

            // 7. "Already tidy" is only said when the scan could open everything.
            look(every(false)); vm.scanUnread = 3
            ok(vm.unreadNote?.contains("3") == true, "7 off, 3 folders refused: the page says 3 folders were not read (\(vm.unreadNote ?? "nil"))")
            ok(vm.tidyTitle != t("Already tidy", "Máy đang gọn rồi"), "7 off, 3 folders refused: not called tidy (\(vm.tidyTitle))")
            vm.scanUnread = 0
            ok(vm.unreadNote == nil && vm.tidyTitle == t("Already tidy", "Máy đang gọn rồi"), "7 off but nothing refused in this scan: called tidy")
            look(every(true)); vm.scanUnread = 3
            ok(vm.unreadNote == nil, "7 on: folders no app may open are not reported")
            vm.scanUnread = 0

            // 8. The Trash page: unreadable is not empty.
            let empty = t("The Trash is empty.", "Thùng rác trống.")
            let wasCount = vm.trashCount, wasBlind = vm.trashUnreadable
            vm.trashCount = 0; vm.trashUnreadable = false
            ok(vm.trashLine == empty, "8 readable, no items: \"\(vm.trashLine)\"")
            vm.trashUnreadable = true
            ok(vm.trashLine != empty, "8 unreadable: not called empty (\"\(vm.trashLine)\")")
            vm.trashCount = 2; vm.trashUnreadable = false
            ok(vm.trashLine.contains("2"), "8 two items: \"\(vm.trashLine)\"")

            // 8b. The pages in these states, drawn off screen (nothing shows on the display), saved beside the result
            // file for a look at the real layout.
            @MainActor func draw<V: View>(_ name: String, _ view: V, _ w: CGFloat, _ h: CGFloat) -> Bool {
                let host = NSHostingView(rootView: view.frame(width: w, height: h).background(ThemeBackdrop()))
                let win = NSWindow(contentRect: NSRect(x: -5000, y: -5000, width: w, height: h), styleMask: [.borderless], backing: .buffered, defer: false)
                win.contentView = host; host.layoutSubtreeIfNeeded()
                defer { win.contentView = nil }
                guard let rep = host.bitmapImageRepForCachingDisplay(in: host.bounds) else { return false }
                host.cacheDisplay(in: host.bounds, to: rep)
                guard let png = rep.representation(using: .png, properties: [:]) else { return false }
                return (try? png.write(to: URL(fileURLWithPath: SelfTest.out).deletingLastPathComponent().appendingPathComponent("diskaccess-\(name).png"))) != nil
            }
            let wasPhase = vm.phase, wasCats = vm.cats, wasSize = vm.trashSize
            vm.trashCount = 0; vm.trashSize = 0; vm.trashUnreadable = true
            ok(draw("trash-unread", TrashView(vm: vm), 860, 520), "8b Trash page, unreadable: drawn and saved")
            vm.trashUnreadable = false
            ok(draw("trash-empty", TrashView(vm: vm), 860, 520), "8b Trash page, readable and empty: drawn and saved")
            vm.cats = []; vm.phase = .summary
            look(every(false, but: ["Library/Safari": true])); vm.scanUnread = 3
            ok(draw("smart-partial", SmartView(vm: vm), 860, 620), "8b Smart Scan, Safari only, 3 folders refused: drawn and saved")
            look(every(false)); vm.scanUnread = 412
            ok(draw("smart-off", SmartView(vm: vm), 860, 620), "8b Smart Scan, access off, 412 folders refused: drawn and saved")
            look(every(true)); vm.scanUnread = 0
            ok(draw("smart-full", SmartView(vm: vm), 860, 620), "8b Smart Scan, full access, nothing found: drawn and saved")
            vm.phase = wasPhase; vm.cats = wasCats; vm.trashSize = wasSize
            vm.trashCount = wasCount; vm.trashUnreadable = wasBlind

            // 10. The other pages (08/12/2026): Clean by App, Large Files, Duplicates, Uninstaller, Space Lens, and the
            // Trash size on the Home card, the menu bar and Stats. Same refused folder (mode 000), reached the ways
            // those pages reach a folder: a path looked up inside it, du, the Duplicates walk, Space Lens.
            let pg = d.appendingPathComponent("pages")
            let pOpen = pg.appendingPathComponent("open"), pShut = pg.appendingPathComponent("shut")
            makeFolder(pOpen, 2_000_000); makeFolder(pShut, 40_000)
            if let f = (try? fm.contentsOfDirectory(at: pOpen, includingPropertiesForKeys: nil))?.first {
                try? Data(contentsOf: f).write(to: pOpen.appendingPathComponent("copy-" + f.lastPathComponent))   // one duplicate pair, a real copy (not an APFS clone)
            }
            let logs = pg.appendingPathComponent("logs"), logsShut = logs.appendingPathComponent("more")
            makeFile(logs.appendingPathComponent("app.log"), 10_000); makeFolder(logsShut, 10_000)
            try? fm.setAttributes([.posixPermissions: 0o000], ofItemAtPath: logsShut.path)
            try? fm.setAttributes([.posixPermissions: 0o000], ofItemAtPath: pShut.path)
            func shutIn(_ l: [String]) -> Bool { l.contains { $0.hasSuffix("/diskaccess/pages/shut") || $0.contains("/diskaccess/pages/shut/") } }

            // 10a. Each page keeps its own list: a mark taken before its scan, read when it ends.
            Unread.reset()
            let m0 = Unread.mark(); Unread.note("/tm-test/a")
            ok(Unread.since(m0) == ["/tm-test/a"], "10a a refusal after the mark is counted (\(Unread.since(m0)))")
            let m1 = Unread.mark()
            ok(Unread.since(m1).isEmpty, "10a nothing new after the next mark")
            Unread.note("/tm-test/a"); Unread.note("/tm-test/a/b"); Unread.note("/tm-test/ab")
            ok(Unread.since(m1) == ["/tm-test/a", "/tm-test/ab"], "10a a folder refused again counts for the newer scan too, one inside it is not counted twice (\(Unread.since(m1)))")
            ok(Unread.under(URL(fileURLWithPath: "/tm-test/a")) == ["/tm-test/a"], "10a under a folder: itself, not a name that only starts the same (\(Unread.under(URL(fileURLWithPath: "/tm-test/a"))))")
            Unread.note("/private/tmp/tm-test-under/s")
            ok(Unread.under(URL(fileURLWithPath: "/tmp/tm-test-under")) == ["/tmp/tm-test-under/s"], "10a under a folder in /tmp: a refusal recorded as /private/tmp counts (\(Unread.under(URL(fileURLWithPath: "/tmp/tm-test-under"))))")
            ok(Unread.outermost(["/private/var/x/s", "/var/x/s", "/var/x/s/in"]) == ["/var/x/s"], "10a /private/var and /var are one folder (\(Unread.outermost(["/private/var/x/s", "/var/x/s", "/var/x/s/in"])))")
            Unread.reset()

            // 10b. Clean by App and the Uninstaller look paths up by name; inside a refused folder that is not "not there".
            var m = Unread.mark()
            ok(!Unread.exists(pShut.appendingPathComponent("Cache/Data")) && Unread.since(m).count == 1 && Unread.since(m).first?.hasSuffix("/diskaccess/pages/shut") == true,
               "10b a path inside a refused folder: not found, and the refused folder itself remembered (\(Unread.since(m).map(SelfTest.short)))")
            m = Unread.mark()
            ok(!Unread.exists(pOpen.appendingPathComponent("not-there")) && Unread.since(m).isEmpty, "10b a path that is not there: not found, nothing remembered")
            ok(Unread.exists(pOpen), "10b a readable folder: found")

            // 10c. du (Space Lens, Uninstaller sizes) goes on past a refused folder and says so on stderr.
            m = Unread.mark()
            ok(Scanner.du(pOpen.path) > 0 && Unread.since(m).isEmpty, "10c du of a readable folder: a size, nothing remembered")
            m = Unread.mark()
            let duAll = Scanner.du(pg.path)
            ok(duAll > 0 && shutIn(Unread.since(m)), "10c du of the parent: a size (\(fmt(duAll))), the refused folder remembered (\(Unread.since(m).map(SelfTest.short)))")

            // 10d. The Duplicates walk.
            m = Unread.mark()
            let groups = Dupes.scan(minBytes: 1, in: [pg]) { _ in }
            ok(groups.count == 1, "10d Duplicates: the pair in the readable folder is found (\(groups.count) group)")
            ok(shutIn(Unread.since(m)), "10d Duplicates: the refused folder remembered (\(Unread.since(m).map(SelfTest.short)))")

            // 10i. Safety: a folder macOS will not let the app look into is never taken for "no database" or
            // "only logs", so it is never ticked or offered whole on a guess.
            ok(Scanner.holdsDatabase(pShut), "10i a refused folder may hold a database: treated as holding one")
            ok(!Scanner.holdsDatabase(pOpen), "10i a readable folder without one: no database")
            ok(Scanner.holdsDatabaseDeep(pg), "10i a folder with a refused level inside: treated as holding a database (deep check)")
            ok(!Scanner.holdsDatabaseDeep(pOpen), "10i a readable folder without one: no database (deep check)")
            let logRow = Scanner.logItems([CleanItem(url: logs, size: 20_000, selected: true)]).first
            ok(logRow?.selected == false, "10i a logs folder with a refused level: not ticked (\(logRow?.reason ?? "no note"))")

            // 10e. Space Lens on that folder: the page counts what it could not measure.
            let wasLens = vm.lensPath, wasCache = vm.sizeCache
            vm.lensPath = []; vm.sizeCache = [:]; vm.unreadBy[.lens] = nil
            vm.openLens(pg)
            await wait(20) { !vm.lensBusy }
            ok(vm.unreadBy[.lens] == 2, "10e Space Lens: both refused folders (shut, logs/more) are counted for the folder on screen (\(vm.unreadBy[.lens].map(String.init) ?? "nil"))")

            // 10f. The line each page shows.
            look(every(false)); vm.unreadBy[.large] = 2
            ok(vm.unreadLine(.large)?.contains("2") == true, "10f access off, 2 folders refused: Large Files says so (\(vm.unreadLine(.large) ?? "nil"))")
            vm.unreadBy[.large] = 0
            ok(vm.unreadLine(.large) == nil, "10f nothing refused: no line")
            look(every(true)); vm.unreadBy[.large] = 2
            ok(vm.unreadLine(.large) == nil, "10f full access: no line (folders no app may open are not reported)")
            look(every(false, but: ["Library/Safari": true]))
            ok(vm.unreadLine(4)?.contains("4") == true, "10f part of the access: the line shows (\(vm.unreadLine(4) ?? "nil"))")

            // 10g. The Trash size on the Home card, the menu bar and Stats.
            let notRead = t("Not read", "Chưa đọc được")
            let tc = vm.trashCount, ts = vm.trashSize, tb = vm.trashUnreadable
            vm.trashCount = 0; vm.trashSize = 0; vm.trashUnreadable = true
            ok(vm.trashShown == notRead, "10g unreadable Trash: \"\(vm.trashShown)\", not \(fmt(0))")
            vm.trashUnreadable = false
            ok(vm.trashShown == fmt(0), "10g readable empty Trash: \"\(vm.trashShown)\"")
            vm.trashCount = 3; vm.trashSize = 5_000_000; vm.trashUnreadable = true
            ok(vm.trashShown == fmt(5_000_000), "10g items seen: the size (\"\(vm.trashShown)\")")

            // 10h. The pages, drawn off screen for a look.
            look(every(false, but: ["Library/Safari": true]))
            vm.trashCount = 0; vm.trashSize = 0; vm.trashUnreadable = true
            let wasPhase2 = vm.phase, wasLarge = vm.large, wasLP = vm.largePhase, wasDupes = vm.dupes
            let wasReports = vm.appReports, wasScanned = vm.appScanned, wasSel = vm.appSel
            vm.phase = .idle
            ok(draw("home-trash-unread", SmartView(vm: vm), 860, 620), "10h Home, Trash card unreadable: drawn and saved")
            vm.large = []; vm.largePhase = .review; vm.unreadBy[.large] = 7
            ok(draw("large", LargeView(vm: vm), 860, 520), "10h Large Files, 7 folders refused: drawn and saved")
            vm.dupes = []; vm.unreadBy[.dupes] = 3
            ok(draw("dupes", DupesView(vm: vm), 860, 520), "10h Duplicates, 3 folders refused: drawn and saved")
            vm.appReports = []; vm.appScanned = true; vm.appSel = nil; vm.unreadBy[.byapp] = 12
            ok(draw("byapp", ByAppView(vm: vm), 860, 520), "10h Clean by App, 12 folders refused: drawn and saved")
            ok(draw("lens", LensView(vm: vm), 860, 520), "10h Space Lens on the test folder: drawn and saved")
            // The Uninstaller scans when it opens with an empty list: give it a few real apps (read only) so it draws
            // the page, not "Looking at your apps".
            let wasApps = vm.apps, wasTab = vm.appsTab, wasSelApp = vm.selApp, wasLeft = vm.leftovers
            let few = Array(Apps.list().prefix(4))
            if let first = few.first {
                vm.apps = few; vm.appsBusy = false; vm.leftovers = []; vm.unreadBy[.apps] = 4
                vm.appsTab = 1
                ok(draw("apps-leftovers", AppsView(vm: vm), 860, 520), "10h Uninstaller, Leftovers tab, 4 folders refused: drawn and saved")
                vm.appsTab = 0; vm.selApp = first.id; vm.relatedLoading = nil; vm.relatedUnread[first.id] = 2
                ok(draw("apps-related", AppsView(vm: vm), 860, 560), "10h Uninstaller, one app, 2 folders refused for its related files: drawn and saved")
            } else { skipped += 1; say("SKIP 10h Uninstaller: no app found to draw with") }
            vm.apps = wasApps; vm.appsTab = wasTab; vm.selApp = wasSelApp; vm.leftovers = wasLeft; vm.relatedUnread = [:]
            vm.phase = wasPhase2; vm.large = wasLarge; vm.largePhase = wasLP; vm.dupes = wasDupes
            vm.appReports = wasReports; vm.appScanned = wasScanned; vm.appSel = wasSel
            vm.trashCount = tc; vm.trashSize = ts; vm.trashUnreadable = tb
            vm.stopLens(); vm.lensPath = wasLens; vm.sizeCache = wasCache; vm.lensNodes = []
            vm.unreadBy = [:]
            try? fm.setAttributes([.posixPermissions: 0o755], ofItemAtPath: pShut.path)
            try? fm.setAttributes([.posixPermissions: 0o755], ofItemAtPath: logsShut.path)

            // 12. Found in the 1.0.2 code review (11/12/2026).
            // 12a. Only macOS refusing a folder (EPERM) means access is missing: a folder this account cannot open
            // (mode 000, a root-owned ~/.Trash after sudo) or a file where a folder is expected proves nothing. Up to
            // the review such a Trash kept a Mac with Full Disk Access on at "partly on" for good.
            let p12 = d.appendingPathComponent("probe")
            let pOk = p12.appendingPathComponent("ok"), pNo = p12.appendingPathComponent("mode000"), pFile = p12.appendingPathComponent("file")
            try? fm.createDirectory(at: pOk, withIntermediateDirectories: true); try? fm.createDirectory(at: pNo, withIntermediateDirectories: true)
            makeFile(pFile, 100)
            try? fm.setAttributes([.posixPermissions: 0o000], ofItemAtPath: pNo.path)
            ok(DiskAccess.readAt(pOk.path) == true, "12a a folder that opens: listed")
            ok(DiskAccess.readAt(pNo.path) == nil, "12a a folder with mode 000 (EACCES, not macOS privacy): proves nothing (\(String(describing: DiskAccess.readAt(pNo.path))))")
            ok(DiskAccess.readAt(pFile.path) == nil, "12a a file where a folder is expected: proves nothing (\(String(describing: DiskAccess.readAt(pFile.path))))")
            ok(DiskAccess.readAt(p12.appendingPathComponent("none").path) == nil, "12a not there: proves nothing")
            try? fm.setAttributes([.posixPermissions: 0o755], ofItemAtPath: pNo.path)

            // 12b. The folders named in the reminder follow a language switch at once.
            let wasLang = appLang
            vm.setLang("en")
            look(every(true, but: ["Library/Messages": false]))
            vm.setLang("vi")
            ok(vm.refusedFolders == ["Tin nhắn"], "12b switched to Vietnamese: the refused folder is named in Vietnamese (\(vm.refusedFolders))")
            vm.setLang("en")
            ok(vm.refusedFolders == ["Messages"], "12b switched back to English: named in English (\(vm.refusedFolders))")
            vm.setLang(wasLang)

            // 12c. Space Lens stopped while a folder loads: the line counts that folder, not the one shown before.
            let wasLens2 = vm.lensPath
            vm.lensPath = [pg, pOpen]; vm.unreadBy[.lens] = 2
            vm.stopLens()
            ok(vm.unreadBy[.lens] == 0, "12c stopped in a folder with nothing refused: no count left from the folder before (\(vm.unreadBy[.lens].map(String.init) ?? "nil"))")
            vm.lensPath = wasLens2

            // 12d. The "Is Tidymint helping you?" card sends only what PRIVACY.md lists for it: no tools, no days.
            // Counting is off in a self-test; turned on here (own settings, no server reached) as on a real copy.
            let wasUsageTest = Usage.test
            let checkinSuite = UserDefaults(suiteName: "tm-selftest-checkin") ?? .standard
            Usage.test = (checkinSuite, URL(string: "http://127.0.0.1:9")!, { Date() })
            Usage.setConsent(true, from: "selftest")   // the owner said yes (usage-consent tests before that)
            let usageOn = Usage.on
            let f12 = CheckIn.shared.fields(["answer": "helpful"])
            Usage.test = wasUsageTest
            ok(usageOn, "12d counting on, as on a real copy")
            ok(f12["usage"] == nil && f12["answer"] == "helpful", "12d the card's answer carries no usage field (\(f12.keys.sorted()))")

            // 12e. The Cloud page counts the folders macOS refused, like the other scan pages (read only: du).
            vm.unreadBy[.cloud] = nil
            vm.scanCloud()
            await wait(120) { !vm.cloudBusy }
            ok(vm.unreadBy[.cloud] != nil, "12e Cloud scan: refused folders counted (\(vm.unreadBy[.cloud].map(String.init) ?? "nil"))")
            look(every(false)); vm.unreadBy[.cloud] = 3
            ok(draw("cloud", CloudView(vm: vm), 860, 520), "12e Cloud page, 3 folders refused: drawn and saved")
            vm.unreadBy = [:]

            // 12f. A disabled main button on the two flat themes, drawn for a look (text over the faded fill).
            let wasTheme = appTheme
            for th in ["mint", "starwhite"] {
                appTheme = th
                let row = HStack(spacing: 20) { PrimaryButton(title: t("Clean", "Dọn"), action: {}, disabled: true); PrimaryButton(title: t("Clean", "Dọn"), action: {}) }.padding(30)
                ok(draw("button-\(th)", row, 360, 120), "12f \(th): disabled and enabled main button drawn and saved")
            }
            appTheme = wasTheme
            look(every(false, but: ["Library/Safari": true]))

            // 11. Junk macOS keeps shut, and why a clean could not move an item (09/12/2026). Up to 1.0.1 a shut folder was
            // listed and ticked, and the usage counts said only "refused", with no reason and no path in the log.
            let p11 = d.appendingPathComponent("refuse")
            let locked = p11.appendingPathComponent("locked-cache"), loose = p11.appendingPathComponent("loose-cache")
            for f in [locked, loose] {
                try? fm.createDirectory(at: f, withIntermediateDirectories: true)
                try? Data(repeating: 1, count: 8192).write(to: f.appendingPathComponent("blob"))
            }
            try? fm.setAttributes([.immutable: true], ofItemAtPath: locked.path)   // macOS answers EPERM, as for ~/Library/Caches/CloudKit
            let made = Scanner.make([locked, loose], running: []).map(\.url.lastPathComponent)
            ok(made == ["loose-cache"], "11a a junk folder macOS keeps shut is left out, an open one stays (\(made))")
            ok(!Scanner.movable(locked) && Scanner.movable(loose), "11a movable: the shut folder no, the open one yes")
            let gone = p11.appendingPathComponent("gone-cache")
            let outside = URL(fileURLWithPath: "/private/tmp/tm-refuse-\(getpid())")   // outside the home: refused before any move
            let r11 = vm.trash([outside, locked, gone], label: "self-test refusals")
            ok(r11.0 == 0 && r11.1 == 3 && fm.fileExists(atPath: locked.path), "11b three refused, nothing moved (\(r11))")
            ok(vm.lastRefusedBy == ["refused_safe": 1, "refused_perm": 1, "refused_gone": 1], "11b each refusal has its reason (\(vm.lastRefusedBy))")
            ok(vm.lastErrDetail.contains(outside.path), "11c the log line of a refusal outside the safe area names the path (\(vm.lastErrDetail))")
            ok(Usage.moreKeys.suffix(4) == ["refused_perm", "refused_safe", "refused_gone", "refused_other"] && Usage.moreKeys.count <= 20,
               "11d the four reasons are sent with the per-day counts, \(Usage.moreKeys.count) of at most 20")
            try? fm.setAttributes([.immutable: false], ofItemAtPath: locked.path)

            // 13. A folder macOS refuses with EACCES, not EPERM (13/12/2026): no write permission on the folder itself (as
            // for a cache `sudo` left owned by root), or an ACL that denies deleting it. 1.0.2 listed both, and every clean
            // ended with them refused. A file without write permission still moves, so it stays listed.
            let shutDir = d.appendingPathComponent("unwritable")
            let readOnly = shutDir.appendingPathComponent("readonly-cache"), denied = shutDir.appendingPathComponent("denied-cache")
            for f in [readOnly, denied] {
                try? fm.createDirectory(at: f, withIntermediateDirectories: true)
                try? Data(repeating: 1, count: 8192).write(to: f.appendingPathComponent("blob"))
            }
            let roFile = shutDir.appendingPathComponent("readonly.log")
            try? Data(repeating: 1, count: 8192).write(to: roFile)
            try? fm.setAttributes([.posixPermissions: 0o444], ofItemAtPath: roFile.path)
            try? fm.setAttributes([.posixPermissions: 0o555], ofItemAtPath: readOnly.path)
            func chmod(_ a: [String]) { let p = Process(); p.executableURL = URL(fileURLWithPath: "/bin/chmod"); p.arguments = a; try? p.run(); p.waitUntilExit() }
            chmod(["+a", "everyone deny delete", denied.path])
            let made12 = Scanner.make([readOnly, denied, roFile], running: []).map(\.url.lastPathComponent)
            ok(made12 == ["readonly.log"], "13a folders without write or delete permission are left out, a read-only file stays (\(made12))")
            let r12 = vm.trash([readOnly, denied], label: "self-test unwritable")
            ok(r12.0 == 0 && vm.lastRefusedBy == ["refused_perm": 2], "13b macOS does refuse both, as refused_perm (\(r12), \(vm.lastRefusedBy))")
            // The note must not send the person to Full Disk Access alone: it does not open a folder shut by its own permissions.
            ok(vm.lastErr.contains("Finder"), "13c the reason shown also points at the folder's permissions (\(vm.lastErr))")
            try? fm.setAttributes([.posixPermissions: 0o755], ofItemAtPath: readOnly.path)
            chmod(["-N", denied.path])
            try? fm.setAttributes([.posixPermissions: 0o644], ofItemAtPath: roFile.path)

            // 9. This copy, for real: what macOS answers now, and what the Trash page then says.
            DiskAccess.read = real; vm.checkFullDiskAccess()
            say("this copy: level \(vm.diskAccess), refused \(vm.refusedFolders), Trash listable: \(trashReadable)")
            _ = await trashNow(vm)
            ok(vm.trashUnreadable == !trashReadable, "9 real Trash: unreadable flag \(vm.trashUnreadable) matches a direct listing (\(trashReadable ? "listed" : "refused"))")
            if trashReadable { skipped += 1; say("SKIP 9 real unreadable Trash: this copy can read the Trash") }
            else {
                ok(vm.trashLine != empty, "9 real unreadable Trash: the page says \"\(vm.trashLine)\"")
                ok(vm.diskAccess != .full, "9 real unreadable Trash: not counted as full access (level \(vm.diskAccess))")
            }

            // The folder is this test's own (made above, nothing of the person's): removed directly.
            try? fm.removeItem(at: d)
            finish()
        }
    }
}
