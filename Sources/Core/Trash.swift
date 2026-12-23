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

// Trash and Undo: every clean goes through here. Items only move to the Trash, each run is recorded so it can be put back.

extension Scanner {
    /// Refuse paths that resolve outside the user's home (symlink escape), or that are too shallow to be junk. Two places
    /// outside the home are allowed, each only below its root: this user's folders under /private/var/folders, and the
    /// scratch folders Claude Code gives a session under /private/tmp/claude-<uid>.
    /// `_CS_DARWIN_USER_CACHE_DIR` and `_CS_DARWIN_USER_TEMP_DIR`, symlinks resolved, without the trailing slash.
    static let userVarDirs: [String] = [_CS_DARWIN_USER_CACHE_DIR, _CS_DARWIN_USER_TEMP_DIR].compactMap { key in
        var buf = [CChar](repeating: 0, count: 1024)
        guard confstr(key, &buf, buf.count) > 0 else { return nil }
        let p = URL(fileURLWithPath: String(cString: buf)).resolvingSymlinksInPath().path
        return p.count > 20 ? (p.hasSuffix("/") ? String(p.dropLast()) : p) : nil
    }
    /// Files in iCloud "Desktop & Documents" are moved to the Trash by the File Provider daemon, which first asks macOS
    /// whether this app may use the Documents (or Desktop) folder. Asked cold, that check answers "would require prompt" and
    /// fails with error 513; once refused, the process stays refused. A Spotlight lookup on the folder settles the folder
    /// permission first (Full Disk Access covers it), and the move then works. Verified on macOS 26, 05/11/2026:
    /// without the lookup 0/4 runs passed, with it 3/3. Runs once per launch, only for paths inside these folders.
    private nonisolated(unsafe) static var warmed = Set<String>()
    static func warmProtectedFolders(for urls: [URL]) {
        for name in ["Documents", "Desktop"] {
            let dir = home.appendingPathComponent(name).path
            guard !warmed.contains(dir), urls.contains(where: { $0.path == dir || $0.path.hasPrefix(dir + "/") }) else { continue }
            warmed.insert(dir)
            _ = NSMetadataItem(url: URL(fileURLWithPath: dir))?.value(forAttribute: kMDItemContentModificationDate as String)
        }
    }
    static let protectedHomeItems: Set<String> = ["Library", "Desktop", "Documents", "Downloads", "Pictures", "Movies", "Music",
        "Applications", "Public", ".Trash", "Library/Mobile Documents", "Library/Mobile Documents/com~apple~CloudDocs", "Library/CloudStorage"]
    static func safeToTrash(_ u: URL) -> Bool {
        let real = u.resolvingSymlinksInPath().path
        let homeReal = home.resolvingSymlinksInPath().path
        // This user's own cache and temp folders under /private/var/folders (confstr(3)): only items inside them.
        if userVarDirs.contains(where: { real.hasPrefix($0 + "/") }) { return true }
        // The scratch folder Claude Code gives a session: /private/tmp/claude-<this user's id>/<project>/<session>/scratchpad,
        // and what is inside it. Nothing else under /private/tmp. Source: research/nguon-chinh-thuc/claude-app.md
        // (Foundation writes a resolved /private/tmp path as /tmp, so both spellings are read.)
        // The root claude-<uid> must be a real folder owned by this user: /tmp is shared, another account could make it first.
        var tmp = real.split(separator: "/")
        if tmp.first == "private" { tmp.removeFirst() }
        if tmp.count >= 5, tmp[0] == "tmp", tmp[1] == "claude-\(getuid())", tmp[4] == "scratchpad" {
            var st = stat()
            return lstat("/private/tmp/claude-\(getuid())", &st) == 0 && (st.st_mode & S_IFMT) == S_IFDIR && st.st_uid == getuid()
        }
        guard real.hasPrefix(homeReal + "/") || real.hasPrefix("/Volumes/") else { return false }
        let depth = real.split(separator: "/").count
        guard depth >= 3 else { return false }   // /Users/name/x is the shallowest thing allowed
        // Never the standard folders of the home folder themselves, the Trash, the iCloud Drive roots, or a drive's own Trash
        // (Space Lens lists them as bubbles and turns strict off; Finder refuses to delete these too).
        if real.hasPrefix(homeReal + "/") {
            let rest = String(real.dropFirst(homeReal.count + 1))
            if protectedHomeItems.contains(rest) || rest.hasPrefix(".Trash/") { return false }
        } else {
            let parts = real.split(separator: "/")
            if parts.count >= 3, parts[2] == ".Trashes" || parts[2] == ".Trash" { return false }
        }
        return true
    }
}

extension VM {
    /// A drive's ".Trashes" made by macOS: owned by root or with the sticky bit (mode 1333). On drives mounted with
    /// "ignore ownership" the owner reads as the user, so the sticky bit decides; FAT/exFAT have no Unix modes, accept.
    /// A ".Trashes" made by a script (mode 755, seen 04/11/2026) is neither shown nor emptied by Finder, so skip it.
    nonisolated static func isRealDriveTrash(_ trashes: URL) -> Bool {
        var st = stat(); guard stat(trashes.path, &st) == 0 else { return false }
        if st.st_uid == 0 || (st.st_mode & S_ISVTX) != 0 { return true }
        var fs = statfs(); guard statfs(trashes.path, &fs) == 0 else { return false }
        let type = withUnsafeBytes(of: fs.f_fstypename) { String(cString: $0.bindMemory(to: CChar.self).baseAddress!) }
        return ["msdos", "exfat"].contains(type)
    }

    func refreshTrash(done: (() -> Void)? = nil) {
        let t = Scanner.trashURL
        trashGen += 1; let gen = trashGen
        // Demo shots show sample numbers, never this Mac's Trash (18/12/2026). The new gen drops a read started before.
        if Demo.active { Demo.trash(self); done?(); return }
        Task.detached {
            // Finder's Empty Trash also empties the Trash on each mounted drive (.Trashes/<uid>), so count those too.
            let vols = FileManager.default.mountedVolumeURLs(includingResourceValuesForKeys: [.volumeIsLocalKey], options: [.skipHiddenVolumes]) ?? []
            let uid = getuid()
            // iCloud Drive items trashed in Finder go to a separate Trash (~/Library/Mobile Documents/.Trash, seen 05/11/2026)
            // that Finder shows merged with ~/.Trash. It is NOT read here: touching it makes macOS ask "Tidymint wants to
            // access files managed by iCloud Drive" at every first launch (verified 21/11/2026 on macOS 27 with fresh copies:
            // 2 of 2 asked, 0 of 1 without this read). So the count leaves out what Finder trashed from iCloud Drive;
            // what Tidymint trashes lands in ~/.Trash and is counted. Emptying goes through Finder and empties both.
            let local = [t]
            let trashes = local + vols.filter { $0.path.hasPrefix("/Volumes/") && (try? $0.resourceValues(forKeys: [.volumeIsLocalKey]))?.volumeIsLocal == true }
                .map { $0.appendingPathComponent(".Trashes/\(uid)") }
                .filter { FileManager.default.fileExists(atPath: $0.path) && VM.isRealDriveTrash($0.deletingLastPathComponent()) }
            // One walk per Trash: (count, size). Both skip hidden files: Finder leaves a .DS_Store in an empty drive Trash
            // (seen 06/11/2026), which made an empty Trash read "8 KB".
            // Hidden folders count (a trashed .venv or .build is real data, found in review 11/2026); only Finder's own
            // bookkeeping files are left out.
            let each = trashes.map { tr -> (Int, Int64) in
                let kids = Scanner.children(tr, hidden: true).filter { let n = $0.lastPathComponent; return n != ".DS_Store" && !n.hasPrefix("._") && n != ".localized" }
                return (kids.count, kids.reduce(Int64(0)) { $0 + Scanner.size($1) })
            }
            let s = each.reduce(Int64(0)) { $0 + $1.1 }, c = each.reduce(0) { $0 + $1.0 }
            // A Trash macOS refuses to list reads as no items: say "not read", never "empty" (asked the same way as
            // the access check, so the self-test can stand in for macOS).
            let blind = DiskAccess.read(".Trash") == false
            let drives: [(String, Int, Int64)] = zip(trashes, each).dropFirst(local.count).compactMap { u, e in
                e.0 == 0 ? nil : (u.deletingLastPathComponent().deletingLastPathComponent().lastPathComponent, e.0, e.1)
            }
            await MainActor.run {
                guard gen == self.trashGen else { return }   // a newer refresh started: drop this older result
                self.trashSize = s; self.trashCount = c; self.trashOnDrives = drives
                if self.trashUnreadable != blind { self.trashUnreadable = blind }
                if c == 0 { self.trashLeftNote = nil }
                done?()
            }
        }
    }

    /// Move items to the Trash and remember where each one went, so the whole run can be undone.
    /// `strict` refuses what `Scanner.safeToTrash` refuses: outside the home folder (but for its two allowed places) or too
    /// close to its root (off only for a folder the user picked by hand).
    func trash(_ urls: [URL], label: String = "", strict: Bool = true, alsoUndo: [Journal.Entry] = [], sizes: [URL: Int64] = [:]) -> (Int, Int) {
        var ok = 0, fail = 0
        var errDetail = ""
        var why: [String: Int] = [:]   // the refused items by reason, sent with the per-day counts (from 1.0.2)
        lastOK = []; lastErr = ""; lastRefusedBy = [:]
        TrashHint.quiet()
        if Demo.active { lastErr = t("demo mode, nothing is moved", "chế độ demo, không chuyển gì"); return (0, urls.count) }
        var moved: [Journal.Entry] = alsoUndo
        // An item inside another item of the same run goes with its parent (a node_modules inside a folder that is
        // listed too): moved on its own first, Undo would rebuild an empty parent and then skip the real one.
        let all = Set(urls.map { $0.standardizedFileURL.path })
        let urls = urls.filter { u in
            var p = u.standardizedFileURL.deletingLastPathComponent().path
            while p.count > 1 { if all.contains(p) { return false }; p = (p as NSString).deletingLastPathComponent }
            return true
        }
        Scanner.warmProtectedFolders(for: urls)
        for u in urls {
            if IgnoreList.contains(u.path) {
                fail += 1; why["refused_other", default: 0] += 1
                if lastErr.isEmpty { lastErr = t("in the Ignore list", "nằm trong danh sách Bỏ qua") }
                continue
            }
            if strict && !Scanner.safeToTrash(u) {
                fail += 1; why["refused_safe", default: 0] += 1
                if lastErr.isEmpty {
                    lastErr = t("refused, path is outside the safe area", "từ chối, đường dẫn nằm ngoài vùng an toàn")
                    // Up to 1.0.1 this line had no path, so a refusal here could not be traced (09/12/2026).
                    let real = u.resolvingSymlinksInPath().path
                    errDetail = "at \(u.path)" + (real == u.path ? "" : " -> \(real)")
                }
                continue
            }
            let size = sizes[u] ?? Scanner.size(u)   // known sizes skip a full re-walk of the folder on the main thread
            var dest: NSURL?
            do { try FileManager.default.trashItem(at: u, resultingItemURL: &dest); ok += 1; lastOK.insert(u)
                 if let d = dest as URL? { moved.append(Journal.Entry(from: u.path, to: d.path, size: size)) } }
            catch {
                // iCloud Drive file: the standard Trash refused, move it into ~/.Trash directly.
                // Only for iCloud Drive on the startup volume: anything else (external or network drive, other errors)
                // is reported, never copied across drives. Source: research/nguon-chinh-thuc/macos-thung-rac.md
                if isICloudDriveOnHomeVolume(u), FileManager.default.fileExists(atPath: u.path), let d = try? moveToUserTrash(u) {
                    ok += 1; lastOK.insert(u)
                    let ns = error as NSError
                    log(t("Trash refused \(u.lastPathComponent) (\(ns.domain) \(ns.code)), moved it into ~/.Trash directly.",
                          "macOS từ chối đưa \(u.lastPathComponent) vào Thùng rác (\(ns.domain) \(ns.code)), đã chuyển thẳng vào ~/.Trash."))
                    moved.append(Journal.Entry(from: u.path, to: d.path, size: size))
                    continue
                }
                fail += 1
                let reason = VM.refusalReason(error, u)
                why[reason, default: 0] += 1
                if lastErr.isEmpty {
                    let ns = error as NSError
                    let text: String
                    if reason == "refused_gone" { text = t("file no longer exists (already moved?)", "file không còn ở đó (có thể đã xoá trước)") }
                    else if reason == "refused_perm" {
                        text = t("macOS did not allow this item to be moved. Check Full Disk Access, or the folder's permissions in Finder.", "macOS không cho chuyển mục này. Kiểm tra Truy cập toàn bộ ổ đĩa, hoặc xem quyền của thư mục trong Finder.")
                    } else { text = ns.localizedDescription }
                    lastErr = text
                    let under = (ns.userInfo[NSUnderlyingErrorKey] as? NSError).map { " < \($0.domain) \($0.code)" } ?? ""
                    errDetail = "\(ns.domain) \(ns.code)\(under) at \(u.path)"
                }
            }
        }
        if !lastErr.isEmpty { log("ERROR trash: \(lastErr)" + (errDetail.isEmpty ? "" : " [\(errDetail)]")) }
        Usage.count("refused", fail)
        for (k, n) in why { Usage.count(k, n) }
        lastRefusedBy = why; lastErrDetail = errDetail
        if !moved.isEmpty { undoable = Journal.save(Journal.Session(date: Date(), label: label, entries: moved)) }
        return (ok, fail)
    }

    /// Why an item did not reach the Trash, as one of the per-day keys: gone before the move, macOS gave no permission
    /// (Cocoa 513 or 257, or EPERM or EACCES under it), or anything else.
    static func refusalReason(_ error: Error, _ u: URL) -> String {
        var st = stat()
        if lstat(u.path, &st) != 0 && errno == ENOENT { return "refused_gone" }
        let ns = error as NSError
        if ns.code == NSFileWriteNoPermissionError || ns.code == NSFileReadNoPermissionError { return "refused_perm" }
        if let under = ns.userInfo[NSUnderlyingErrorKey] as? NSError, under.domain == NSPOSIXErrorDomain,
           under.code == Int(EPERM) || under.code == Int(EACCES) { return "refused_perm" }
        return "refused_other"
    }

    /// One item to the Trash for a feature that keeps its own record of where things went and puts them back itself.
    /// Same guards as `trash` (demo mode, Ignore list, safe area, iCloud Drive fallback), but the clean journal is left
    /// alone, so the Undo of the last clean stays. Says where the item went, or why it was refused.
    enum QuietTrash { case moved(URL?), refused(String) }
    static func trashQuiet(_ u: URL) -> QuietTrash {
        if Demo.active { return .refused(t("demo mode, nothing is moved", "chế độ demo, không chuyển gì")) }
        if IgnoreList.contains(u.path) { return .refused(t("in the Ignore list", "nằm trong danh sách Bỏ qua")) }
        guard Scanner.safeToTrash(u) else { return .refused(t("refused, path is outside the safe area", "từ chối, đường dẫn nằm ngoài vùng an toàn")) }
        TrashHint.quiet()
        Scanner.warmProtectedFolders(for: [u])
        var dest: NSURL?
        do { try FileManager.default.trashItem(at: u, resultingItemURL: &dest); return .moved(dest as URL?) }
        catch {
            // Same fallback as `trash`: an iCloud Drive item on the startup volume the standard Trash refused.
            if isICloudDriveOnHomeVolume(u), FileManager.default.fileExists(atPath: u.path), let d = try? moveToUserTrash(u) { return .moved(d) }
            let ns = error as NSError
            if !FileManager.default.fileExists(atPath: u.path) { return .refused(t("file no longer exists", "file không còn ở đó")) }
            if ns.code == NSFileWriteNoPermissionError || ns.code == 513 || ns.code == 257 { return .refused(t("no permission to move it to the Trash", "không có quyền chuyển vào Thùng rác")) }
            return .refused(ns.localizedDescription)
        }
    }

    /// Put everything from the last run back where it was (only items still sitting in the Trash).
    /// Returns the entries that really went back; nil when nothing was tried (no session, demo mode, or the person
    /// answered Cancel), so a caller that keeps its own record can tell the two apart.
    @discardableResult func undoLast() -> [Journal.Entry]? {
        guard let s = undoable else { return nil }
        // Demo sessions live only in memory: never touch the real Undo journal or activity log.
        if Demo.active { undoable = nil; return nil }
        let needsPassword = s.entries.contains { ((try? FileManager.default.attributesOfItem(atPath: $0.to)[.ownerAccountID] as? NSNumber)?.intValue) == 0 }
        guard confirm(t("Undo the last clean\(sessionName(s))?", "Hoàn tác lần dọn vừa rồi\(sessionName(s))?"),
                      t("\(plural(s.entries.count, "item")) (\(fmt(s.size))) \(s.entries.count == 1 ? "goes back to where it was" : "go back to where they were").", "\(s.entries.count) mục (\(fmt(s.size))) sẽ trở về chỗ cũ.")
                        + (needsPassword ? t(" macOS will ask for an administrator password.", " macOS sẽ hỏi mật khẩu quản trị.") : ""),
                      t("Put Back", "Trả về chỗ cũ")) else { return nil }
        let r = Journal.restore(s)
        dupAfterUndo(s.date, back: Set(r.back.map(\.from)), settled: r.failed.isEmpty)
        lastResult = t("Put back \(plural(r.ok, "item"))\(sessionName(s)).", "Đã trả về \(r.ok) mục\(sessionName(s)).") + (r.skipped > 0 ? t(" \(r.skipped) were already gone or replaced.", " \(r.skipped) mục đã mất hoặc đã có file mới ở chỗ cũ.") : "")
            + (r.failed.isEmpty ? "" : t(" \(r.failed.count) could not be put back and are still in the Trash.", " \(r.failed.count) mục chưa trả về được, vẫn nằm trong Thùng rác."))
        // What that clean reported is no longer true once its files are back (found on Ultra 02/12/2026): its result card
        // on a list page still said "2 items moved to the Trash" after Undo on the Trash page, and the Done page still said
        // "442 KB tidier". The card closes and its page says what came back instead; the Done page counts only what is
        // still in the Trash. Nothing came back (all failed): both stay as they are.
        let cardPage = doneInfo?.session == s.date ? doneInfo?.page : nil
        undoNote = (page == .trash ? (cardPage ?? .trash) : (doneInfo?.page ?? page), lastResult)
        if r.ok > 0 {
            Usage.count("undo")
            if cardPage != nil { doneInfo = nil }
            if lastFreedSession == s.date {
                lastFreed = r.failed.reduce(0) { $0 + $1.size }; lastCount = r.failed.count
                // Everything came back: Clean Now goes back to its start, as its own Undo button does, instead of
                // "Already tidy, nothing safe to clean" over the junk that just came back (review 03/12/2026).
                lastFreedUndone = r.failed.isEmpty
            }
        }
        log(t("Undo: put back \(plural(r.ok, "item")), skipped \(r.skipped), failed \(r.failed.count).", "Hoàn tác: đã trả về \(r.ok) mục, bỏ qua \(r.skipped), chưa trả được \(r.failed.count)."))
        // What could not be moved back (a cancelled password prompt, for one) keeps its record, so Undo can be tried again.
        if r.failed.isEmpty { undoable = nil; Journal.clear() }
        else { undoable = Journal.save(Journal.Session(date: s.date, label: s.label, entries: r.failed)) }
        refreshTrash(); refreshDisk()
        return r.back
    }

    func emptyTrash() {
        // The demo shows sample Trash numbers (refreshTrash): emptying would empty this Mac's real Trash (code review of 1.0.6).
        if Demo.active { lastErr = t("demo mode, nothing is emptied", "chế độ demo, không đổ gì"); return }
        guard confirm(t("Empty Trash?", "Đổ Thùng rác?"), t("\(plural(trashCount, "item")), \(fmt(trashSize)). This cannot be undone.", "\(trashCount) mục, \(fmt(trashSize)). Đổ rồi không lấy lại được."), t("Empty Trash", "Đổ Thùng rác")) else { return }
        // Off the main thread with a long timeout: a large Trash can take Finder minutes, and a 60 s Apple event timeout (-1712)
        // used to be shown as a missing Automation permission while Finder kept emptying.
        let before = trashSize
        Task.detached {
            let r = FinderOps.run("with timeout of 3600 seconds\ntell application \"Finder\" to empty trash\nend timeout")
            await MainActor.run { [weak self] in self?.afterEmptyTrash(r, before: before) }
        }
    }

    /// What the page shows after Finder answered Empty Trash. Internal, not private, so the self-test `emptytrash-after`
    /// can give it each answer Finder can give without emptying anything (02/12/2026).
    func afterEmptyTrash(_ r: FinderOps.Result, before: Int64) {
        switch r {
        case .cancelled:
            break   // The person cancelled Finder's own confirmation: nothing happened, nothing to report.
        case .notAllowed:
            log("ERROR empty Trash: Automation not allowed")
            _ = confirm(t("Could not empty the Trash", "Chưa đổ được Thùng rác"),
                        t("Allow Tidymint to control Finder in System Settings > Privacy & Security > Automation, then try again.",
                          "Cho phép Tidymint điều khiển Finder trong Cài đặt hệ thống > Quyền riêng tư & Bảo mật > Tự động hoá, rồi thử lại."), "OK")
        case .failed(let msg) where msg.contains("-1712"):
            log("Empty Trash: Finder is still working (timeout)")
            trashLeftNote = t("Finder is still emptying the Trash. The numbers update when it is done.", "Finder vẫn đang đổ Thùng rác. Số liệu sẽ cập nhật khi xong.")
        case .failed(let msg):
            log("ERROR empty Trash: \(msg)")
            _ = confirm(t("Could not empty the Trash", "Chưa đổ được Thùng rác"),
                        t("Finder did not empty it (\(msg)). Try again, or empty it from Finder.", "Finder chưa đổ (\(msg)). Thử lại, hoặc đổ từ Finder."), "OK")
        case .ok:
            log(t("Emptied Trash: \(fmt(before))", "Đã dọn sạch Thùng rác: \(fmt(before))"))
            Usage.count("empty_trash")
            // Finder can leave items behind (seen 04/11/2026). Check again once Finder is done: if the Trash is empty,
            // Undo can no longer put anything back; if not, say what is left and keep Undo.
            trashLeftNote = nil
            // A "Put back" note from an earlier Undo no longer fits once the Trash is emptied (seen 02/12/2026: the Trash
            // page said "Put back 1 item" under "The Trash is empty").
            undoNote = nil
            DispatchQueue.main.asyncAfter(deadline: .now() + 2) { [weak self] in
                self?.refreshTrash { [weak self] in
                    guard let self else { return }
                    if self.trashCount == 0 { self.undoable = nil; Journal.clear(); return }
                    self.trashLeftNote = t("Finder did not empty everything: \(plural(self.trashCount, "item")) \(self.trashCount == 1 ? "is" : "are") still there. Open the Trash in Finder to have a look, then empty it again.",
                                           "Finder chưa đổ hết: còn \(self.trashCount) mục. Mở Thùng rác trong Finder để xem, rồi đổ lại.")
                    // Usually an app still holds a file open (seen 08/11/2026: a virtual machine holding files in the
                    // iCloud Trash). Name it, so the person knows what to quit.
                    Task.detached {
                        let who = trashHolders()
                        guard !who.isEmpty else { return }
                        await MainActor.run { [weak self] in
                            guard let self, self.trashLeftNote != nil, self.trashCount > 0 else { return }
                            let names = who.prefix(3).joined(separator: ", ")
                            self.trashLeftNote = t("Finder did not empty everything: \(plural(self.trashCount, "item")) \(self.trashCount == 1 ? "is" : "are") still there, held open by \(names). Quit \(who.count == 1 ? "it" : "them"), then empty the Trash again.",
                                                   "Finder chưa đổ hết: còn \(self.trashCount) mục, đang bị \(names) giữ. Tắt app đó rồi đổ lại.")
                        }
                    }
                }
            }
        }
        refreshTrash(); refreshDisk()
    }

}

/// Run lsof (read-only) and return its output, or nil when it could not run. A UTF-8 locale is set because without one
/// lsof prints non-ASCII bytes as \xNN (measured 11/2026 on lsof 4.91: "Dự án" came back as "D\xe1\xbb\xb1 \xc3\xa1n"), and
/// -n -P -l keep it from looking up host, port and user names (no network lookups, and faster).
func lsofOutput(_ args: [String]) -> String? {
    let p = Process(); p.executableURL = URL(fileURLWithPath: "/usr/sbin/lsof")
    p.arguments = ["-n", "-P", "-l"] + args
    var env = ProcessInfo.processInfo.environment; env["LC_ALL"] = "en_US.UTF-8"; p.environment = env
    let out = Pipe(); p.standardOutput = out; p.standardError = FileHandle.nullDevice
    guard (try? p.run()) != nil else { return nil }
    let d = out.fileHandleForReading.readDataToEndOfFile(); p.waitUntilExit()
    return String(data: d, encoding: .utf8)
}

/// Names of this user's apps that hold a file open inside a Trash folder. Empty when none or unknown.
func trashHolders() -> [String] {
    guard let s = lsofOutput(["-u", String(getuid()), "-F", "pcn"]) else { return [] }
    var pid: pid_t = 0, cmd = "", found: [String] = []
    for line in s.split(separator: "\n") {
        if line.hasPrefix("p") { pid = pid_t(line.dropFirst()) ?? 0 }
        else if line.hasPrefix("c") { cmd = String(line.dropFirst()) }
        else if line.hasPrefix("n/"), line.contains("/.Trash/") || line.contains("/.Trashes/"), !cmd.isEmpty {
            // The app's own name when macOS knows it (lsof gives the process name, often cut short).
            let name = NSRunningApplication(processIdentifier: pid)?.localizedName ?? cmd
            if !found.contains(name) { found.append(name) }
        }
    }
    return found
}

/// Move a file into ~/.Trash directly (used when the standard Trash refuses, e.g. iCloud Drive files).
/// True for an iCloud Drive file (inside ~/Library/Mobile Documents, or ~/Desktop and ~/Documents synced to iCloud) on the same volume as the home folder.
func isICloudDriveOnHomeVolume(_ u: URL) -> Bool {
    let home = URL(fileURLWithPath: NSHomeDirectory())
    let icloud = home.appendingPathComponent("Library/Mobile Documents").resolvingSymlinksInPath().path + "/"
    // Also iCloud "Desktop & Documents Folders": ~/Desktop and ~/Documents stay in place but are iCloud items.
    var fresh = URL(fileURLWithPath: u.path); fresh.removeAllCachedResourceValues()
    let ubiquitous = (try? fresh.resourceValues(forKeys: [.isUbiquitousItemKey]).isUbiquitousItem) == true
    guard ubiquitous || u.resolvingSymlinksInPath().path.hasPrefix(icloud) else { return false }
    let a = try? u.resourceValues(forKeys: [.volumeIdentifierKey]).volumeIdentifier as? NSObject
    let b = try? home.resourceValues(forKeys: [.volumeIdentifierKey]).volumeIdentifier as? NSObject
    guard let a, let b else { return false }
    return a.isEqual(b)
}

func moveToUserTrash(_ u: URL) throws -> URL {
    let trash = URL(fileURLWithPath: NSHomeDirectory()).appendingPathComponent(".Trash")
    var dest = trash.appendingPathComponent(u.lastPathComponent)
    var n = 2
    let base = u.deletingPathExtension().lastPathComponent, ext = u.pathExtension
    while FileManager.default.fileExists(atPath: dest.path) {
        dest = trash.appendingPathComponent(ext.isEmpty ? "\(base) \(n)" : "\(base) \(n).\(ext)"); n += 1
    }
    try FileManager.default.moveItem(at: u, to: dest)
    return dest
}

/// Undo journal: where the last clean moved each item. One session only, stored as JSON next to the activity log.
enum Journal {
    struct Entry: Codable { let from: String; let to: String; let size: Int64 }
    struct Session: Codable {
        let date: Date; let label: String; let entries: [Entry]
        var size: Int64 { entries.reduce(0) { $0 + $1.size } }
    }
    static var path: String { Stats.dir + "/last-clean.json" }
    static func load() -> Session? {
        guard let d = FileManager.default.contents(atPath: path), let s = try? JSONDecoder().decode(Session.self, from: d) else { return nil }
        // Only worth offering while something from that run is still in the Trash.
        return s.entries.contains { FileManager.default.fileExists(atPath: $0.to) } ? s : nil
    }
    @discardableResult static func save(_ s: Session) -> Session {
        _ = Stats.path
        if let d = try? JSONEncoder().encode(s) { try? d.write(to: URL(fileURLWithPath: path)) }
        return s
    }
    static func clear() { try? FileManager.default.removeItem(atPath: path) }
    /// `skipped`: gone from the Trash, or something new sits at the old place. `failed`: still in the Trash with the
    /// old place free, but the move back did not happen.
    /// `back`: the entries that really went back to their old place (Duplicates rebuilds its list from these).
    static func restore(_ s: Session) -> (ok: Int, skipped: Int, failed: [Entry], back: [Entry]) {
        var ok = 0, skipped = 0, failed: [Entry] = [], back: [Entry] = []
        let fm = FileManager.default
        // Parents first: putting a child back creates its parent folder, and the parent's own entry would then be skipped.
        let entries = s.entries.enumerated().sorted { a, b in
            let da = a.element.from.split(separator: "/").count, db = b.element.from.split(separator: "/").count
            return da != db ? da < db : a.offset < b.offset
        }.map(\.element)
        for e in entries {
            // lstat, not fileExists: a relative symlink is dangling while it sits in the Trash, and fileExists follows links
            // (seen 10/11/2026: Ollama's manifests-v2 link was skipped on Undo).
            func present(_ p: String) -> Bool { (try? fm.attributesOfItem(atPath: p)) != nil }
            guard present(e.to), !present(e.from) else { skipped += 1; continue }
            // After a restart /tmp is empty: the folders above a Claude scratch folder are made again private (700), as Claude
            // Code makes them, or other accounts could read the project names (review 27/11/2026).
            let parent = (e.from as NSString).deletingLastPathComponent
            let claudeTmp = ["/private/tmp/claude-\(getuid())/", "/tmp/claude-\(getuid())/"].contains { e.from.hasPrefix($0) }
            try? fm.createDirectory(atPath: parent, withIntermediateDirectories: true, attributes: claudeTmp ? [.posixPermissions: 0o700] : nil)
            do { try fm.moveItem(atPath: e.to, toPath: e.from); ok += 1; back.append(e) } catch {
                // An app owned by root needs a password to go back too: Finder moves it and macOS asks. Same name only.
                let folder = (e.from as NSString).deletingLastPathComponent
                if (e.to as NSString).lastPathComponent == (e.from as NSString).lastPathComponent,
                   case .ok = FinderOps.move(e.to, into: folder), fm.fileExists(atPath: e.from) { ok += 1; back.append(e) } else { failed.append(e) }
            }
        }
        return (ok, skipped, failed, back)
    }
}

extension String {
    /// A reason (`lastErr`) put inside a sentence that ends with its own full stop: some reasons, and most of macOS's
    /// own messages, end with one, which showed "..".
    var noStop: String { hasSuffix(".") ? String(dropLast()) : self }
}
