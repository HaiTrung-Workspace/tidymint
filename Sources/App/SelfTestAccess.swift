// Dev build only. Self-tests for what macOS lets the app read (DiskAccess, Unread): `--selftest diskaccess` and
// `--selftest unread-real`. Part of `CleanTest` (SelfTestClean.swift), which holds the helpers used here.
import AppKit
import SwiftUI

#if TIDYMINT_DEV   // self-tests are compiled into Dev builds only

extension CleanTest {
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
#endif
