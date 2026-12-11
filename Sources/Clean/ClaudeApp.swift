import SwiftUI
import AppKit

// MARK: - Claude (the Claude app and Claude Code), rows for Clean by App

// Source: research/nguon-chinh-thuc/claude-app.md (Anthropic's documentation, read 27/11/2026; measured on a real Mac).
//   /private/tmp/claude-<uid>/<project>/<session>/scratchpad   the scratch folder Claude Code gives each session.
//       It lasts as long as the session's transcript. A session opened in the Claude app has no retention limit
//       by default, so its scratch folder stays until the Mac restarts. Offered for review, never ticked, and only
//       when nothing inside changed for `idleDays`: a session that is still working writes there.
//   ~/.claude/projects                                          conversation history. Locked. The official way to
//       remove it is `claude purge`.
//   ~/Library/Application Support/Claude/vm_bundles             the virtual machine Cowork runs in, plus the disk that
//       holds the home folders of Cowork sessions (the user's files). Locked.
// A scratch folder moved elsewhere with CLAUDE_CODE_TMPDIR is not looked for.
enum ClaudeApp {
    static let fm = FileManager.default
    static var home: URL { Scanner.home }
    static let idleDays = 3

    /// The tree Claude Code keeps under the system temp folder for this user. Scanner.safeToTrash allows a
    /// "scratchpad" folder three levels below it, and nothing else in /private/tmp.
    static var tmpRoot: URL { URL(fileURLWithPath: "/private/tmp/claude-\(getuid())", isDirectory: true) }
    static var history: URL { home.appendingPathComponent(".claude/projects") }
    static var vm: URL { home.appendingPathComponent("Library/Application Support/Claude/vm_bundles") }
    static var present: Bool {
        fm.fileExists(atPath: home.appendingPathComponent(".claude").path) || fm.fileExists(atPath: home.appendingPathComponent("Library/Application Support/Claude").path)
    }

    private static func isDir(_ u: URL) -> Bool {
        let v = try? u.resourceValues(forKeys: [.isDirectoryKey, .isSymbolicLinkKey])
        return v?.isDirectory == true && v?.isSymbolicLink != true
    }

    /// Size, number of files and the newest change inside a folder (the folder itself counts). A change is the later of
    /// the content date (mtime) and the attribute date (ctime): `cp -p` and `rsync -a` write files with the source's old
    /// mtime, but the ctime is the moment they were written (review 27/11/2026). macOS's tmp_cleaner reads ctime too.
    private static func measure(_ dir: URL) -> (size: Int64, files: Int, newest: Date) {
        let keys: [URLResourceKey] = [.totalFileAllocatedSizeKey, .fileAllocatedSizeKey, .isRegularFileKey, .contentModificationDateKey, .attributeModificationDateKey]
        var size: Int64 = 0, files = 0
        func changed(_ v: URLResourceValues) -> Date { max(v.contentModificationDate ?? .distantPast, v.attributeModificationDate ?? .distantPast) }
        var newest = (try? dir.resourceValues(forKeys: [.contentModificationDateKey, .attributeModificationDateKey])).map(changed) ?? .distantPast
        if let en = fm.enumerator(at: dir, includingPropertiesForKeys: keys, options: [], errorHandler: { u, e in Unread.note(u, e); return true }) {
            for case let f as URL in en {
                guard let v = try? f.resourceValues(forKeys: Set(keys)) else { continue }
                size += Int64(v.totalFileAllocatedSize ?? v.fileAllocatedSize ?? 0)
                if v.isRegularFile == true { files += 1 }
                let d = changed(v); if d > newest { newest = d }
            }
        }
        return (size, files, newest)
    }

    /// "-Users-name-Documents-site" is how Claude Code writes the project's folder: show it without the home part.
    static func projectName(_ encoded: String) -> String {
        let h = home.path.map { $0.isLetter || $0.isNumber ? String($0) : "-" }.joined()
        var n = encoded
        if n.hasPrefix(h + "-") { n = String(n.dropFirst(h.count + 1)) } else if n == h { n = "~" }
        return n.isEmpty ? encoded : n
    }

    /// One row per session whose scratch folder holds something and has been left alone for `idleDays`.
    static func scratchRows() -> [AppRow] {
        let cutoff = Date().addingTimeInterval(-Double(idleDays) * 86400)
        var rows: [AppRow] = []
        for project in Scanner.children(tmpRoot, hidden: true) where isDir(project) {
            for session in Scanner.children(project, hidden: true) where isDir(session) {
                let pad = session.appendingPathComponent("scratchpad")
                guard isDir(pad), Scanner.safeToTrash(pad), !Scanner.skip(pad.path) else { continue }   // skip: protected words too
                let m = measure(pad)
                guard m.size > 0, m.files > 0, m.newest < cutoff else { continue }
                let sub = t("Last changed \(shortDate(m.newest)) · \(plural(m.files, "file"))", "Sửa lần cuối \(shortDate(m.newest)) · \(m.files) file")
                rows.append(AppRow(id: "claude-scratch|" + pad.path, title: projectName(project.lastPathComponent), sub: sub,
                                   size: m.size, count: m.files, urls: [pad], month: nil, selected: false))
            }
        }
        return rows.sorted { $0.size > $1.size }
    }

    /// Shown locked.
    static func historyRows() -> [AppRow] {
        guard fm.fileExists(atPath: history.path) else { return [] }
        let s = Scanner.size(history)
        guard s > 0 else { return [] }
        return [AppRow(id: "claude-history|" + history.path, title: t("Conversation history", "Lịch sử trò chuyện"), sub: "~/.claude/projects",
                       size: s, count: 1, urls: [history], month: nil, selected: false)]
    }
    /// Shown locked.
    static func vmRows() -> [AppRow] {
        guard fm.fileExists(atPath: vm.path) else { return [] }
        let s = Scanner.size(vm)
        guard s > 0 else { return [] }
        return [AppRow(id: "claude-vm|" + vm.path, title: t("Cowork virtual machine", "Máy ảo của Cowork"), sub: "~/Library/Application Support/Claude/vm_bundles",
                       size: s, count: 1, urls: [vm], month: nil, selected: false)]
    }
}
