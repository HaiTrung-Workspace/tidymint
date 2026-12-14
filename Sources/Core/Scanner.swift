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

// MARK: - What macOS lets the app read

/// How much of the protected part of the home folder this app may read. Up to macOS 27.2 Full Disk Access is all or
/// nothing. From macOS 27.3 a person can allow single folders instead (Apple Developer News, 16/11/2026), so one
/// protected folder that opens no longer proves the others do: each one is asked on its own.
enum DiskAccess {
    enum Level: Equatable { case full, partial, none }
    /// Protected folders the scans rely on, with the name shown to the person. The app already lists each of them
    /// elsewhere (the first four here since 0.3, the Trash for its size), so asking adds no new read.
    static let probes: [(path: String, en: String, vi: String)] = [
        ("Library/Safari", "Safari", "Safari"), ("Library/Mail", "Mail", "Mail"), ("Library/Messages", "Messages", "Tin nhắn"),
        ("Library/Cookies", "Cookies", "Cookie"), (".Trash", "Trash", "Thùng rác")]
    /// One folder, by its path under the home folder. nil: not there (nothing to prove either way), true: listed,
    /// false: macOS refused. A variable so the self-test can stand in for macOS (`--selftest diskaccess`).
    nonisolated(unsafe) static var read: (String) -> Bool? = { rel in readAt(NSHomeDirectory() + "/" + rel) }
    /// Opening the folder is enough to know, and costs the same for a Trash of ten items or a hundred thousand (it
    /// runs on every return to the app). Only macOS keeping it shut counts as a refusal: a folder this account cannot
    /// open (mode 000, a root-owned ~/.Trash after sudo, EACCES) or a file where a folder is expected proves nothing,
    /// otherwise a Mac with Full Disk Access on stays "partly on" for good (1.0.2 code review, 11/12/2026). Any other
    /// error still counts as refused, so access is never called full on a doubt.
    static func readAt(_ p: String) -> Bool? {
        guard FileManager.default.fileExists(atPath: p) else { return nil }
        guard let dir = opendir(p) else { let e = errno; return e == EACCES || e == ENOTDIR ? nil : false }
        closedir(dir); return true
    }
    /// The level, and the index in `probes` of each folder macOS refused.
    static func check() -> (level: Level, refused: [Int]) {
        let answers = probes.map { read($0.path) }
        let refused = answers.indices.filter { answers[$0] == false }
        // No protected folder exists at all (fresh account): nothing to prove either way, do not nag.
        if refused.isEmpty { return (.full, []) }
        return (answers.contains(true) ? .partial : .none, refused)
    }
}

/// Folders a scan asked for and macOS refused to open. A refused folder reads as empty, so without this list an
/// unread folder and a clean one look the same on the page. Filled by `Scanner.children`, the size walks, `du` and
/// `exists`, from any thread. Each page takes a `mark()` before its scan and reads `since(mark)` when it ends, so pages
/// scanning at the same time never clear each other's list; Space Lens reads what is `under` the folder it shows.
enum Unread {
    private static let lock = NSLock()
    /// Path, and the number of the note that last named it (a refusal seen again counts for the newer scan too).
    private nonisolated(unsafe) static var paths = [String: UInt64]()
    private nonisolated(unsafe) static var serial: UInt64 = 0
    /// True for "not allowed to read" only (Cocoa 257, POSIX EPERM or EACCES, also when wrapped). A folder that is
    /// not there is not a refusal.
    static func refused(_ e: Error) -> Bool {
        let ns = e as NSError
        if ns.domain == NSCocoaErrorDomain && ns.code == NSFileReadNoPermissionError { return true }
        if ns.domain == NSPOSIXErrorDomain && (ns.code == Int(EPERM) || ns.code == Int(EACCES)) { return true }
        if let under = ns.userInfo[NSUnderlyingErrorKey] as? NSError { return refused(under) }
        return false
    }
    static func note(_ url: URL, _ e: Error) {
        guard refused(e) else { return }
        note(url.path)
    }
    static func note(_ path: String) { lock.lock(); serial += 1; paths[path] = serial; lock.unlock() }
    static func reset() { lock.lock(); paths.removeAll(); lock.unlock() }
    static var count: Int { lock.lock(); defer { lock.unlock() }; return paths.count }
    static var all: [String] { lock.lock(); defer { lock.unlock() }; return paths.keys.sorted() }
    /// Where a scan starts: `since` this mark gives what it was refused.
    static func mark() -> UInt64 { lock.lock(); defer { lock.unlock() }; return serial }
    static func since(_ m: UInt64) -> [String] { lock.lock(); defer { lock.unlock() }; return outermost(paths.filter { $0.value > m }.map(\.key)) }
    /// Every refused folder noted at or under `root` since launch (by its written and its resolved path).
    static func under(_ root: URL) -> [String] {
        // Both sides as /var and /tmp: standardizing and resolving a /private/tmp or /private/var URL drop "/private",
        // while a walk or du records the path as written, so a folder there never matched (diskaccess 10e, 14/12/2026).
        let roots = Set([root.path, root.standardizedFileURL.path, root.resolvingSymlinksInPath().path].map(plain))
        lock.lock(); defer { lock.unlock() }
        return outermost(paths.keys.filter { k in let p = plain(k); return roots.contains { p == $0 || p.hasPrefix($0 == "/" ? "/" : $0 + "/") } })
    }
    /// /private/var/x is /var/x and /private/tmp/x is /tmp/x.
    static func plain(_ p: String) -> String { ["/private/var/", "/private/tmp/"].contains { p.hasPrefix($0) } ? String(p.dropFirst(8)) : p }
    /// One entry per folder the person would have to allow: a folder inside one already listed is not counted again,
    /// and /private/var is /var (a walk names the resolved path, du the written one).
    static func outermost(_ l: [String]) -> [String] {
        let norm = Set(l.map(plain)).sorted()
        var out: [String] = []
        for p in norm where !out.contains(where: { p.hasPrefix($0 == "/" ? "/" : $0 + "/") }) { out.append(p) }
        return out
    }
    /// `fileExists` that tells a refusal from a miss: a path inside a folder macOS keeps shut cannot even be looked up
    /// (EPERM), and is remembered here instead of passing for "not there".
    static func exists(_ url: URL) -> Bool {
        var st = stat()
        if stat(url.path, &st) == 0 { return true }
        let e = errno
        if e == EPERM || e == EACCES {
            // The refusal is on a folder above: remember the deepest one that can still be looked at (the one
            // macOS keeps shut), not a name that may not even exist inside it.
            var p = url.deletingLastPathComponent()
            while p.path != "/" { var s = stat(); if stat(p.path, &s) == 0 { break }; p = p.deletingLastPathComponent() }
            note(p.path)
        }
        return false
    }
}

// MARK: - Scanner

enum Scanner {
    static let home = URL(fileURLWithPath: NSHomeDirectory())
    static let lib = home.appendingPathComponent("Library")
    static let fm = FileManager.default

    /// Places Tidymint never lists or touches: cloud-synced roots, iCloud Drive internals, keychains, Mail, Apple's own caches.
    /// Anchored to ~/Library (up to 0.4 these were loose words, so a file named "Passwords export.csv" vanished from every scan).
    static let neverPrefixes = ["Library/CloudStorage/", "Library/Mobile Documents/", "Library/Keychains/", "Library/Mail/", "Library/Caches/com.apple."]
        .map { home.path + "/" + $0 }

    static func size(_ url: URL) -> Int64 {
        var isDir: ObjCBool = false
        guard fm.fileExists(atPath: url.path, isDirectory: &isDir), !isLibrary(url.path) else { return 0 }
        let keys: [URLResourceKey] = [.totalFileAllocatedSizeKey, .fileAllocatedSizeKey]
        if !isDir.boolValue {
            let v = try? url.resourceValues(forKeys: Set(keys))
            return Int64(v?.totalFileAllocatedSize ?? v?.fileAllocatedSize ?? 0)
        }
        var total: Int64 = 0
        if let en = fm.enumerator(at: url, includingPropertiesForKeys: keys, options: [], errorHandler: { u, e in Unread.note(u, e); return true }) {
            for case let f as URL in en {
                if isLibrary(f.path) { en.skipDescendants(); continue }
                if let v = try? f.resourceValues(forKeys: Set(keys)) {
                    total += Int64(v.totalFileAllocatedSize ?? v.fileAllocatedSize ?? 0)
                }
            }
        }
        return total
    }

    /// What is in a folder. A folder macOS refuses to open gives an empty list, and is remembered in `Unread`.
    static func children(_ url: URL, hidden: Bool = false) -> [URL] {
        do { return try fm.contentsOfDirectory(at: url, includingPropertiesForKeys: nil, options: hidden ? [] : [.skipsHiddenFiles]) }
        catch { Unread.note(url, error); return [] }
    }

    /// Size on disk by `/usr/bin/du -skx` (Space Lens, Uninstaller, Cloud). du goes on past a folder it may not open
    /// and only says so on stderr, as "du: <path>: Operation not permitted": each such folder is remembered in
    /// `Unread`. stdout and stderr share one pipe, so a long list of refusals cannot fill a pipe nobody reads.
    nonisolated static func du(_ path: String, _ options: [String] = []) -> Int64 {
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/usr/bin/du")
        p.arguments = ["-skx"] + options + [path]
        let pipe = Pipe(); p.standardOutput = pipe; p.standardError = pipe
        do { try p.run() } catch { return 0 }
        let d = pipe.fileHandleForReading.readDataToEndOfFile(); p.waitUntilExit()
        var kb: Int64 = 0
        for line in (String(data: d, encoding: .utf8) ?? "").split(separator: "\n") {
            if line.hasPrefix("du: ") {
                // macOS's du prints strerror in English whatever the language of the Mac.
                for end in [": Operation not permitted", ": Permission denied"] where line.hasSuffix(end) {
                    Unread.note(String(line.dropFirst(4).dropLast(end.count)))
                }
            } else if let n = Int64(line.split(whereSeparator: { $0 == "\t" || $0 == " " }).first ?? "") {
                kb = n   // -s: one total line, the path after a tab
            }
        }
        return kb * 1024
    }

    static func runningKeys() -> [String] {
        var k: [String] = []
        for app in NSWorkspace.shared.runningApplications where app.activationPolicy == .regular {
            let n = app.localizedName ?? ""
            let b = app.bundleIdentifier ?? ""
            switch true {
            case n.contains("Chrome"): k += ["/Google/", "/Caches/Google", "com.google.Chrome"]   // ~/Library/Caches/Google itself ends in "Google"
            case n.contains("Slack"): k += ["slack", "Slack"]
            case n.contains("Zalo"): k += ["Zalo", "zalo"]
            case n.contains("Telegram"): k += ["keepcoder", "Telegram"]
            case n.contains("Edge"): k += ["Edge"]
            case n.contains("Notion"): k += ["Notion", "notion"]
            case n == "Code" || b.contains("VSCode"): k += ["/Code/", "vscode"]
            case n.contains("Safari"): k += ["Safari"]
            case n.contains("Outlook"): k += ["Outlook"]
            case n.contains("WhatsApp"): k += ["whatsapp", "WhatsApp"]
            case n.contains("Firefox"): k += ["Firefox", "Mozilla"]
            // Xcode and Simulator: their data lives under Developer/, which holds no bundle id to match.
            case b == "com.apple.dt.Xcode" || b == "com.apple.iphonesimulator": k += ["/Developer/Xcode/", "/Developer/CoreSimulator/"]
            default: break
            }
            if !b.isEmpty { k.append(b) }
        }
        return k
    }

    /// Without Full Disk Access, touching the Photos or Music libraries makes macOS pop a permission dialog
    /// for each, even though the app only measures them. They are never cleaned, so in that case they are left out.
    static var limited = false
    static let libraries = ["Photos Library.photoslibrary", "/Pictures/Photos Library", "/Music/Music/", "/Music/iTunes/", ".musiclibrary"]
    static func isLibrary(_ p: String) -> Bool { limited && libraries.contains { p.contains($0) } }

    /// Fixed places above, any Photos library, and the words the user added in Settings › Protected (matched anywhere).
    static func blocked(_ p: String) -> Bool {
        let q = p + "/"
        if neverPrefixes.contains(where: { q.hasPrefix($0) }) { return true }
        if p.split(separator: "/").contains(where: { $0.hasSuffix(".photoslibrary") }) { return true }
        return Prefs.protectedKeywords.contains { !$0.isEmpty && p.localizedCaseInsensitiveContains($0) }
    }
    static func skip(_ p: String) -> Bool { blocked(p) || isLibrary(p) || IgnoreList.contains(p) }

    /// Chat and app databases with their journals. A folder holding one is never offered as a whole.
    static let dbExts: Set<String> = ["db", "sqlite", "sqlite3", "db-wal", "db-shm", "sqlite-wal", "sqlite-shm", "wal", "shm", "realm"]
    /// Also catches databases named without an extension, like Telegram's "db_sqlite", "db_sqlite-wal", "db_sqlite-shm", "db_sqlite-guard".
    static func isDatabase(_ u: URL) -> Bool {
        if dbExts.contains(u.pathExtension.lowercased()) { return true }
        let n = u.lastPathComponent.lowercased()
        return n.range(of: #"(sqlite3?|realm|\.db)(-wal|-shm|-journal|-guard)?$"#, options: .regularExpression) != nil
    }
    /// True when the item is a database file or a folder with a database among its direct children. A folder macOS
    /// will not list may hide one: the answer is then yes, so it is never offered or ticked as a whole (08/12/2026; up to
    /// then an unreadable folder read as "no database").
    static func holdsDatabase(_ u: URL) -> Bool {
        if isDatabase(u) { return true }
        do { return try fm.contentsOfDirectory(at: u, includingPropertiesForKeys: nil, options: []).contains { isDatabase($0) } }
        catch { Unread.note(u, error); return Unread.refused(error) }
    }
    /// Same question for the whole folder, every level down (sandboxed apps keep their database under Data/Library/...).
    /// Stops at the first database found; no depth or count limit, so the answer is never a guess. Runs off the main thread.
    static func holdsDatabaseDeep(_ u: URL) -> Bool {
        if isDatabase(u) { return true }
        // A level macOS refused may hide one: then the answer is yes, as in `holdsDatabase`.
        var shut = false
        guard let en = fm.enumerator(at: u, includingPropertiesForKeys: nil, options: [], errorHandler: { f, e in
            Unread.note(f, e); if Unread.refused(e) { shut = true }; return true
        }) else { return false }
        for case let f as URL in en where isDatabase(f) { return true }
        return shut
    }

    /// Running state by bundle id (exact), the reliable way to tell "Zalo" from "Zalo Helper".
    static func running(_ bundleIDs: [String]) -> NSRunningApplication? {
        for b in bundleIDs { if let a = NSRunningApplication.runningApplications(withBundleIdentifier: b).first { return a } }
        return nil
    }
    static func quit(_ bundleIDs: [String]) { bundleIDs.forEach { NSRunningApplication.runningApplications(withBundleIdentifier: $0).forEach { $0.terminate() } } }

    /// Every non-empty folder is listed (since 0.5.0; up to 0.4 anything under 512 KB was silently left out).
    /// Small ones are grouped on screen, see `Category.smallLimit`.
    /// Folders macOS keeps on every volume (a drive's Trash, Spotlight index, file system events...). Large Files lists hidden
    /// files since 0.5.0, but these are never the user's files and "moving" a file from a drive's Trash to the Trash frees nothing.
    static let systemHiddenDirs: Set<String> = [".Trashes", ".Trash", ".Spotlight-V100", ".fseventsd", ".TemporaryItems", ".DocumentRevisions-V100", "$RECYCLE.BIN"]
    /// Folders in ~/Library/Caches that hold downloaded AI models (many GB, not rebuilt on their own), so they are
    /// never part of "User Cache Files": Hugging Face models of Mac apps, GGUF files llama.cpp fetched, Whisper models of Buzz.
    static let modelCaches: Set<String> = ["huggingface", "llama.cpp", "Buzz"]
    /// Whether macOS lets this app move the item to the Trash: the folder it sits in takes changes, the item is not shut
    /// with EPERM (what macOS answers for a folder it protects, such as ~/Library/Caches/CloudKit, and for an item locked
    /// with the immutable flag), a folder itself takes changes (moving it rewrites its ".." entry, so mode 0555 or a
    /// folder `sudo` left owned by root is refused with EACCES), and no ACL denies deleting it. A file without write
    /// permission still moves. Checked on macOS 27.2.1: 09/12/2026 (EPERM), 13/12/2026 (folders, ACL).
    static func movable(_ u: URL) -> Bool {
        if access(u.deletingLastPathComponent().path, W_OK) != 0 { return false }
        var st = stat()
        guard lstat(u.path, &st) == 0 else { return true }   // gone or unreadable: the move itself says why
        let kind = st.st_mode & S_IFMT
        if kind == S_IFLNK { return true }                   // the link moves, not what it points to
        if access(u.path, W_OK) != 0 && (errno == EPERM || kind == S_IFDIR) { return false }
        if access(u.path, _DELETE_OK) != 0 && errno != ENOENT { return false }
        return true
    }

    /// Up to 1.0.1 a junk item macOS keeps shut was listed and ticked, and a clean could only report it as refused (the
    /// likely source of the refusals counted 05–08/12/2026, about one per clean of the scan page; not proven, the counts
    /// had no reason then). Now it is left out.
    static func make(_ urls: [URL], running: [String], defaultOn: Bool = true, minSize: Int64 = 1) -> [CleanItem] {
        var out: [CleanItem] = []
        for u in urls where !skip(u.path) && movable(u) {
            let s = size(u)
            guard s >= minSize else { continue }
            let isRunning = running.contains { u.path.contains($0) }
            out.append(CleanItem(url: u, size: s, selected: defaultOn && !isRunning, running: isRunning))
        }
        return out.sorted { $0.size > $1.size }
    }

    /// A folder named "logs" inside an app's data can hold more than logs. Outside ~/Library/Logs it is ticked only when
    /// everything in it looks like a log (.log, .txt, .gz, .jsonl, .crash, .ips, .diag); otherwise listed with a note.
    static func logItems(_ items: [CleanItem]) -> [CleanItem] {
        let logRoot = lib.appendingPathComponent("Logs").path + "/"
        let exts: Set<String> = ["log", "txt", "gz", "jsonl", "crash", "ips", "diag", "old", ""]
        return items.map { it in
            var it = it
            guard !(it.url.path + "/").hasPrefix(logRoot) else { return it }
            var onlyLogs = true
            // A level macOS refused was not seen: it may hold more than logs, so the folder is not ticked (08/12/2026).
            if let en = fm.enumerator(at: it.url, includingPropertiesForKeys: [.isRegularFileKey], options: [], errorHandler: { u, e in
                Unread.note(u, e); if Unread.refused(e) { onlyLogs = false }; return true
            }) {
                var n = 0
                for case let f as URL in en {
                    n += 1; if n > 5000 { onlyLogs = false; break }
                    if (try? f.resourceValues(forKeys: [.isRegularFileKey]).isRegularFile) == true,
                       !exts.contains(f.pathExtension.lowercased()) && !f.lastPathComponent.contains(".log") { onlyLogs = false; break }
                }
            }
            if !onlyLogs {
                it.selected = false
                it.reason = t("Holds more than log files, check first", "Có cả file không phải nhật ký, kiểm tra trước")
            }
            return it
        }
    }

    static func findDirs(_ roots: [URL], names: Set<String>, depth: Int) -> [URL] {
        var found: [URL] = []
        func walk(_ u: URL, _ d: Int) {
            guard d <= depth, !blocked(u.path) else { return }
            for c in children(u) {
                var isDir: ObjCBool = false
                guard fm.fileExists(atPath: c.path, isDirectory: &isDir), isDir.boolValue else { continue }
                if names.contains(c.lastPathComponent) { found.append(c) } else { walk(c, d + 1) }
            }
        }
        roots.forEach { walk($0, 1) }
        return found
    }

    /// The module cache of clang and Swift, in the user's cache folder under /private/var/folders
    /// (`<DARWIN_USER_CACHE_DIR>/clang/ModuleCache`). The compiler builds modules again when it needs them; the next
    /// build is slower. Listed from 100 MB, and not ticked while a compiler is running, which reads these files.
    /// Source: research/nguon-chinh-thuc/macos-thu-muc-tam.md (clang Modules documentation; moved to the Trash on a
    /// real Mac 27/11/2026, the next type-check rebuilt it).
    static var moduleCacheURL: URL? {
        var buf = [CChar](repeating: 0, count: 1024)
        guard confstr(_CS_DARWIN_USER_CACHE_DIR, &buf, buf.count) > 0 else { return nil }
        let base = String(cString: buf)
        guard base.count > 20 else { return nil }
        return URL(fileURLWithPath: base).appendingPathComponent("clang/ModuleCache")
    }
    static var buildRunningNote: String { t("A build is running. Clean this after it finishes.", "Đang có bản build chạy. Dọn sau khi build xong.") }
    static func moduleCacheItem() -> [CleanItem] {
        guard let u = moduleCacheURL, fm.fileExists(atPath: u.path), !skip(u.path) else { return [] }
        let s = size(u)
        guard s >= 100_000_000 else { return [] }
        var it = CleanItem(url: u, size: s, selected: true)
        it.label = t("Compiler module cache (clang, Swift)", "Bộ nhớ đệm trình biên dịch (clang, Swift)")
        // running: the group box and Select all leave it unticked, like a cache of an open app. CleanVM.cleanJunk
        // asks again at the moment of cleaning, since a build may start after the scan (review 27/11/2026).
        if compilerRunning() { it.selected = false; it.running = true; it.building = true }
        return [it]
    }
    /// True when a compiler or build tool is running, or when that cannot be told.
    static func compilerRunning() -> Bool {
        let p = Process(); p.executableURL = URL(fileURLWithPath: "/bin/ps"); p.arguments = ["-axo", "comm="]
        let pipe = Pipe(); p.standardOutput = pipe; p.standardError = FileHandle.nullDevice
        do { try p.run() } catch { return true }
        let d = pipe.fileHandleForReading.readDataToEndOfFile(); p.waitUntilExit()
        guard p.terminationStatus == 0, !d.isEmpty else { return true }
        let tools: Set<String> = ["swift-frontend", "swiftc", "swift-build", "swift-driver", "clang", "clang++", "xcodebuild"]
        return String(decoding: d, as: UTF8.self).split(separator: "\n").contains { tools.contains(($0 as NSString).lastPathComponent) }
    }

    static func scanJunk(step: (Int, String) -> Void = { _, _ in }) -> [Category] {
        step(0, "~/Library/Caches")
        let run = runningKeys()
        let AS = lib.appendingPathComponent("Application Support")
        let appRoots = [AS, lib.appendingPathComponent("Containers"), lib.appendingPathComponent("Group Containers")]
        var cats: [Category] = []

        cats.append(Category(id: "usercache", titleEN: "User Cache Files", titleVI: "Bộ nhớ đệm người dùng", icon: "internaldrive",
                             descEN: "Temporary files apps rebuild on their own", descVI: "File tạm, app tự tạo lại khi cần",
                             whyEN: "Apps rebuild these. The first launch after cleaning may be a little slower.", whyVI: "App tự tạo lại. Lần mở đầu sau khi dọn có thể chậm hơn một chút.",
                             items: make(children(lib.appendingPathComponent("Caches")).filter { !modelCaches.contains($0.lastPathComponent) }, running: run)))

        step(1, "~/Library/Application Support, Containers")
        let appCacheNames: Set<String> = ["Cache", "Code Cache", "GPUCache", "DawnCache", "DawnGraphiteCache", "GraphiteDawnCache",
                                          "ShaderCache", "CacheStorage", "CachedData", "CachedExtensionVSIXs", "Crashpad"]
        cats.append(Category(id: "appcache", titleEN: "App Caches", titleVI: "Bộ nhớ đệm trong app", icon: "square.stack.3d.up",
                             descEN: "Web and graphics caches from Chrome, Slack, Notion, VS Code...", descVI: "Bộ nhớ đệm web, đồ hoạ của Chrome, Slack, Notion, VS Code...",
                             whyEN: "Pages and images load from the network again. Logins and settings are not touched.", whyVI: "Trang web, ảnh sẽ tải lại từ mạng. Đăng nhập và cài đặt không bị đụng.",
                             items: make(findDirs(appRoots, names: appCacheNames, depth: 6), running: run)))

        step(2, "~/Library/Logs")
        let logs = [lib.appendingPathComponent("Logs")] + findDirs(appRoots, names: ["logs", "Logs"], depth: 6)
        cats.append(Category(id: "logs", titleEN: "Log Files", titleVI: "Nhật ký (log)", icon: "doc.text",
                             descEN: "Error and activity logs, safe to remove", descVI: "Nhật ký lỗi và hoạt động, xoá an toàn",
                             whyEN: "Only useful when debugging a problem.", whyVI: "Chỉ cần khi đang tìm lỗi.",
                             items: logItems(make(logs, running: run))))

        step(3, "~/.npm, wallpapers")
        var dev: [URL] = []
        let npm = home.appendingPathComponent(".npm/_cacache"); if fm.fileExists(atPath: npm.path) { dev.append(npm) }
        let aer = AS.appendingPathComponent("com.apple.wallpaper/aerials"); if fm.fileExists(atPath: aer.path) { dev.append(aer) }
        cats.append(Category(id: "dev", titleEN: "Developer & Wallpaper Junk", titleVI: "Công cụ và hình nền", icon: "hammer",
                             descEN: "npm cache, compiler module cache, downloaded aerial wallpapers", descVI: "Bộ nhớ đệm npm, bộ nhớ đệm của trình biên dịch, hình nền động đã tải",
                             items: (make(dev, running: run) + moduleCacheItem()).sorted { $0.size > $1.size }))

        let derived = lib.appendingPathComponent("Developer/Xcode/DerivedData")
        if fm.fileExists(atPath: derived.path) {
            cats.append(Category(id: "xcode", titleEN: "Xcode Build Data", titleVI: "Dữ liệu build Xcode", icon: "hammer.circle",
                                 descEN: "DerivedData, one folder per project. Not selected by default", descVI: "DerivedData, mỗi dự án một thư mục. Mặc định không tick",
                                 safety: .review, whyEN: "Xcode rebuilds it. The next build of that project takes longer.", whyVI: "Xcode tự tạo lại. Lần build sau của dự án đó sẽ lâu hơn.",
                                 items: make(children(derived), running: run, defaultOn: false)))
        }

        let projects = Prefs.projectFolders.map { URL(fileURLWithPath: $0) }
        step(4, projects.first.map { $0.path.replacingOccurrences(of: NSHomeDirectory(), with: "~") } ?? "")
        cats.append(Category(id: "drafts", titleEN: "Project Drafts", titleVI: "Nháp trong thư mục dự án", icon: "tray.full",
                             descEN: "_to_delete and _tmp folders in your project folders (set them in Settings)",
                             descVI: "Thư mục _to_delete, _tmp trong thư mục dự án (chọn ở Cài đặt)",
                             safety: .review, whyEN: "Your own drafts. Check the folder before cleaning.", whyVI: "Nháp của chính bạn. Xem lại thư mục trước khi dọn.",
                             items: make(findDirs(projects, names: ["_to_delete", "_to-delete", "_tmp"], depth: 5), running: run, defaultOn: false, minSize: 1)))

        let deps = DevDeps.scan(projects)
        if !deps.isEmpty {
            cats.append(Category(id: "devdeps", titleEN: "Dependencies of Old Projects", titleVI: "Thư viện của dự án lâu không đụng", icon: "shippingbox",
                                 descEN: "node_modules, Python venv, build folders in projects untouched for \(DevDeps.days / 30)+ months. Not selected by default",
                                 descVI: "node_modules, venv Python, thư mục build trong dự án không đổi từ \(DevDeps.days / 30) tháng. Mặc định không tick",
                                 safety: .review, whyEN: "The project's own files say how to rebuild these. Reinstalling takes time and a network connection.",
                                 whyVI: "Chính file của dự án cho biết cách tạo lại. Cài lại cần thời gian và mạng.",
                                 items: deps))
        }

        let trees = DevDeps.worktrees(projects)
        if !trees.isEmpty {
            cats.append(Category(id: "worktrees", titleEN: "Git Worktrees Left Behind", titleVI: "Thư mục làm việc Git bị bỏ lại", icon: "arrow.triangle.branch",
                                 descEN: "Copies of a project made by git or an AI coding tool that git no longer tracks. Not selected by default",
                                 descVI: "Bản sao dự án do git hoặc công cụ AI tạo ra, git không còn theo dõi. Mặc định không tick",
                                 safety: .review, whyEN: "Work that was never committed exists only in these folders. Look inside before cleaning.",
                                 whyVI: "Phần việc chưa commit chỉ nằm trong các thư mục này. Mở xem trước khi dọn.",
                                 items: trees))
        }

        step(5, "~/Downloads")
        let cutoff = Date().addingTimeInterval(-14 * 86400)
        // "Date Added" as Finder shows it (a file unzipped today can carry an old modification date).
        let dls = children(home.appendingPathComponent("Downloads")).filter {
            let v = try? $0.resourceValues(forKeys: [.addedToDirectoryDateKey, .contentModificationDateKey])
            return (v?.addedToDirectoryDate ?? v?.contentModificationDate ?? Date()) < cutoff
        }
        cats.append(Category(id: "downloads", titleEN: "Old Downloads (14+ days)", titleVI: "Downloads cũ hơn 14 ngày", icon: "arrow.down.circle",
                             descEN: "Not selected by default. Review before removing", descVI: "Mặc định không tick, xem rồi chọn",
                             safety: .review, whyEN: "Files you downloaded. Once the Trash is emptied they are gone.", whyVI: "File bạn đã tải. Đổ Thùng rác rồi là mất.",
                             items: make(dls, running: run, defaultOn: false, minSize: 1)))

        return cats.filter { !$0.items.isEmpty }
    }

    /// Scan roots without overlap: resolved paths, and a folder already inside another root is dropped,
    /// so no file is counted twice (it would otherwise show up as its own duplicate).
    static func scanRoots(_ base: [URL], extras: Bool = true) -> [URL] {
        // Base folders stay as written (~/Documents even if it is a link elsewhere), so project folders and
        // the ignore list, saved with those paths, still match. Only the extra folders are resolved.
        let all = base.map(\.standardizedFileURL) + (extras ? Prefs.extraRoots.map { $0.resolvingSymlinksInPath().standardizedFileURL } : [])
        var kept: [URL] = []
        for u in all.sorted(by: { $0.path.count < $1.path.count }) where fm.fileExists(atPath: u.path) {
            if kept.contains(where: { u.path == $0.path || u.path.hasPrefix($0.path + "/") }) { continue }
            kept.append(u)
        }
        return kept
    }

    /// `extras`: also walk the drives and folders added in Settings (the Large & Old Files page). Smart Scan leaves them out
    /// so the quick scan stays quick even with a big external drive attached.
    static func scanLarge(minMB: Int64 = 100, extras: Bool = false) -> [CleanItem] {
        let roots = scanRoots(["Documents", "Downloads", "Desktop", "Movies", "Music", "Pictures"].map { home.appendingPathComponent($0) }, extras: extras)
        let keys: Set<URLResourceKey> = [.totalFileAllocatedSizeKey, .isRegularFileKey, .contentAccessDateKey, .contentModificationDateKey]
        var out: [CleanItem] = []
        for r in roots {
            // Hidden files are included and tagged; packages (app bundles, Final Cut or iMovie libraries...) are listed
            // as one item, never opened, since their insides must be managed by the app that owns them.
            guard let en = fm.enumerator(at: r, includingPropertiesForKeys: Array(keys) + [.isHiddenKey, .isPackageKey], options: [.skipsPackageDescendants],
                                         errorHandler: { u, e in Unread.note(u, e); return true }) else { continue }
            for case let f as URL in en {
                if skip(f.path) || systemHiddenDirs.contains(f.lastPathComponent) { en.skipDescendants(); continue }
                guard let v = try? f.resourceValues(forKeys: keys.union([.isHiddenKey, .isPackageKey])) else { continue }
                if v.isPackage == true {
                    let s = size(f)
                    if s >= minMB * 1_000_000 {
                        var it = CleanItem(url: f, size: s, selected: false, date: v.contentAccessDate ?? v.contentModificationDate)
                        it.reason = t("Package (app or library), manage it in its own app", "Gói của app hoặc thư viện, nên dọn trong app của nó")
                        out.append(it)
                    }
                    continue
                }
                guard v.isRegularFile == true else { continue }
                let s = Int64(v.totalFileAllocatedSize ?? 0)
                if s >= minMB * 1_000_000 {   // base-10 MB, like the label and Finder
                    // "Last opened" as Finder shows it (Spotlight), falling back to the file system dates.
                    let opened = NSMetadataItem(url: f)?.value(forAttribute: "kMDItemLastUsedDate") as? Date
                    var it = CleanItem(url: f, size: s, selected: false, date: opened ?? v.contentAccessDate ?? v.contentModificationDate)
                    // A hidden file is usually something an app or tool keeps on purpose (a VM disk, a sync cache).
                    it.hasDB = isDatabase(f)   // e.g. an app's .db file kept in Movies: flagged like everywhere else
                    if v.isHidden == true || f.path.contains("/.") { it.reason = t("Hidden file, often kept by an app or tool", "File ẩn, thường do app hoặc công cụ giữ") }
                    out.append(it)
                }
            }
        }
        return out.sorted { $0.size > $1.size }
    }

    /// Space Lens: sizes of the direct children of a folder, computed in parallel.
    static func lens(_ url: URL) -> [Node] {
        let kids = children(url, hidden: true)
        var sizes = [Int64](repeating: 0, count: kids.count)
        var dirs = [Bool](repeating: false, count: kids.count)
        let lock = NSLock()
        DispatchQueue.concurrentPerform(iterations: kids.count) { i in
            var isDir: ObjCBool = false
            fm.fileExists(atPath: kids[i].path, isDirectory: &isDir)
            let s = size(kids[i])
            lock.lock(); sizes[i] = s; dirs[i] = isDir.boolValue && !kids[i].pathExtension.lowercased().hasSuffix("app"); lock.unlock()
        }
        return kids.indices.map { Node(url: kids[$0], size: sizes[$0], isDir: dirs[$0]) }
            .filter { $0.size > 0 }.sorted { $0.size > $1.size }
    }

    static var trashURL: URL { home.appendingPathComponent(".Trash") }
}
