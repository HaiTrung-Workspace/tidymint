import Foundation
import AppKit
import CryptoKit
import Security

// One-click update (1.0.1, 26/11/2026).
//
// The daily check (Updates.check, Network.swift) still finds the new version. This file does the rest:
//  1. reads the manifest https://tidymint.app/update.json (version, zip, sha256, size, min_macos, inapp, notes_en, notes_vi);
//     inapp: false sends everyone back to the browser download without a new release;
//  2. downloads the zip (through update.tidymint.app/get, which counts it like the Download button, then GitHub);
//  3. checks size and SHA-256 against the manifest, unzips with ditto into Application Support/<app>/Update (the app's
//     volume; not the temporary folder, where macOS deletes files nobody read for 3 days, and a version may wait
//     longer than that for the app to quit);
//  4. checks the new app: valid signature of every architecture, bundle id of this app, an Apple-issued Developer ID
//     certificate of the team that signed the running app (read from its signature), notarized (spctl), and a version equal to the manifest's and newer than this one;
//  5. swaps the two app folders in one atomic rename (renamex_np RENAME_SWAP): there is never a moment without an app;
//     the signature of the waiting copy is checked again just before, since it may have waited for days;
//     the old one ends up in the staging folder and is deleted at the next launch.
// "Update and reopen" asks the app to quit; the swap happens in applicationWillTerminate, once the quit is certain, and
// a small shell that waits for this process to end opens the app again. A quit that macOS refuses changes nothing.
// With "Install updates when Tidymint quits" on (default on), steps 1-4 run in the background once a version is found,
// and the swap happens when the app quits; the app never quits on its own to install.
// Never on a Dev build, on a copy without a Developer ID signature (a build from the public code), outside
// /Applications or ~/Applications, or where the user cannot write: those keep the browser download. No admin password
// is ever asked for.

struct UpdateManifest: Decodable, Equatable {
    let version: String
    let zip: String
    let sha256: String
    let size: Int
    var min_macos: String? = nil
    var inapp: Bool? = nil
    var notes_en: [String]? = nil
    var notes_vi: [String]? = nil
    var notes: [String] { (appLang == "vi" ? notes_vi : notes_en) ?? [] }
}

@MainActor final class Updater: ObservableObject {
    static let shared = Updater()

    enum Phase: Equatable { case idle, downloading(Double), verifying, ready, installing, failed(String) }
    @Published private(set) var phase: Phase = .idle
    @Published private(set) var manifest: UpdateManifest?
    /// The update card over the main window (UpdateHost). Esc closes it like "Later".
    @Published var showCard = false {
        didSet {
            guard showCard != oldValue else { return }
            if showCard {
                escMonitor = NSEvent.addLocalMonitorForEvents(matching: .keyDown) { e in
                    guard e.keyCode == 53 else { return e }
                    let closed = MainActor.assumeIsolated { () -> Bool in
                        guard Updater.shared.showCard else { return false }
                        Updater.shared.later(); return true
                    }
                    return closed ? nil : e
                }
            } else if let m = escMonitor { NSEvent.removeMonitor(m); escMonitor = nil }
        }
    }
    private var escMonitor: Any?
    /// After an update: the version now running and its notes, for the one-time "Updated to" card.
    @Published var justUpdated: UpdateManifest?

    private let d = UserDefaults.standard
    /// The last steps of the updater, newest last (at most 30 lines), kept in this app's settings so a failed update
    /// can be explained: `defaults read <bundle id> upd-trace`.
    nonisolated static func trace(_ s: String) {
        let d = UserDefaults.standard, f = DateFormatter(); f.dateFormat = "yyyy-MM-dd HH:mm:ss"
        var a = d.stringArray(forKey: "upd-trace") ?? []
        if a.last?.hasSuffix(" " + s) == true { return }   // said again at every check: once is enough
        a.append(f.string(from: Date()) + " " + s); if a.count > 30 { a.removeFirst(a.count - 30) }
        d.set(a, forKey: "upd-trace")
    }
    /// The version the local test feed announced, so the real daily check (which knows nothing of it) does not hide it.
    var testVersion: String? { testFeed != nil ? manifest?.version : nil }
    private var staged: URL?        // the verified new app, inside `stagingDir`
    private var stagingDir: URL?
    private var task: Task<Void, Never>?

    /// "Install updates when Tidymint quits" (Settings). On unless the user turned it off.
    var auto: Bool {
        get { d.object(forKey: "upd-auto") as? Bool ?? true }
        set { objectWillChange.send(); d.set(newValue, forKey: "upd-auto"); if newValue, manifest != nil, phase == .idle { prepare() } }
    }

    /// The manifest address. `--update-feed <url>` replaces it for testing, only with a local address; whatever the feed
    /// says, the new app must still carry the signature of the team that signed this one.
    private var feed: URL { testFeed ?? URL(string: "https://tidymint.app/update.json")! }
    private var testFeed: URL? {
        let a = CommandLine.arguments
        if let i = a.firstIndex(of: "--update-feed"), i + 1 < a.count, let u = URL(string: a[i + 1]),
           ["localhost", "127.0.0.1"].contains(u.host ?? "") { return u }
        return nil
    }

    // MARK: Can this copy replace itself?

    private var appURL: URL { Bundle.main.bundleURL }
    private var bundleID: String { Bundle.main.bundleIdentifier ?? "" }

    /// Why this copy cannot update itself, or nil when it can. Each reason sends the user to the browser download.
    var blocker: String? {
        if isDevBuild { return "dev build" }
        if !Self.runningIsGenuine { return "not signed with a Developer ID" }
        let parent = appURL.deletingLastPathComponent().path
        let home = NSHomeDirectory() + "/Applications"
        if parent != "/Applications" && parent != home { return "not in Applications (\(parent))" }
        let fm = FileManager.default
        if !fm.isWritableFile(atPath: parent) || !fm.isWritableFile(atPath: appURL.path) { return "no write access to \(parent)" }
        return nil
    }
    var canSelfUpdate: Bool { blocker == nil }
    /// What the screens show: the one-click update wherever a user would see it, and on a Dev build too, which must
    /// show everything a user sees (26/11/2026: the owner's copy never shows less than a user's). A Dev build stops
    /// at the last step: the card says it does not update itself.
    var showsOneClick: Bool { canSelfUpdate || isDevBuild }

    /// Signed with a Developer ID Application certificate that Apple issued: the certificate chain every notarized
    /// app has, whoever the developer is. `team` (the Team ID in the certificate) says which developer.
    nonisolated private static func requirement(_ id: String, team: String?) -> SecRequirement? {
        var s = "identifier \"\(id)\" and anchor apple generic"
            + " and certificate 1[field.1.2.840.113635.100.6.2.6] exists"
            + " and certificate leaf[field.1.2.840.113635.100.6.1.13] exists"
        if let team { s += " and certificate leaf[subject.OU] = \"\(team)\"" }
        var r: SecRequirement?
        return SecRequirementCreateWithString(s as CFString, SecCSFlags(), &r) == errSecSuccess ? r : nil
    }
    /// The requirement a new version must meet: this bundle id, and the same Developer ID team as the running app.
    nonisolated private static func requirement(_ id: String) -> SecRequirement? {
        guard let team else { return nil }
        return requirement(id, team: team)
    }
    /// The Team ID the running app is signed with, read from its own signature when that is a valid Developer ID
    /// signature; nil for an ad-hoc build (one made from the public code), which therefore never updates itself.
    /// Not written in the code (review 27/11/2026: the public code names no signing identity): the official app only
    /// takes a version signed by the team that signed it, and a copy someone else signs only takes theirs.
    nonisolated private static let team: String? = {
        var me: SecCode?, st: SecStaticCode?, info: CFDictionary?
        guard SecCodeCopySelf(SecCSFlags(), &me) == errSecSuccess, let code = me,
              let r = requirement(Bundle.main.bundleIdentifier ?? "", team: nil),
              SecCodeCheckValidity(code, SecCSFlags(), r) == errSecSuccess,
              SecCodeCopyStaticCode(code, SecCSFlags(), &st) == errSecSuccess, let st,
              SecCodeCopySigningInformation(st, SecCSFlags(rawValue: kSecCSSigningInformation), &info) == errSecSuccess,
              let t = (info as? [String: Any])?[kSecCodeInfoTeamIdentifier as String] as? String,
              t.range(of: "^[A-Z0-9]{10}$", options: .regularExpression) != nil else { return nil }
        return t
    }()
    nonisolated private static var runningIsGenuine: Bool { team != nil }

    // MARK: Found a version

    /// Called after every update check with the newer version, or nil.
    func found(_ version: String?) {
        guard let version, !CommandLine.arguments.contains("--demo") else { return }
        // Compared as numbers: GitHub's API, the last source of the daily check, gives "v1.0.1" where the manifest says "1.0.1".
        let same: (String) -> Bool = { Updates.parts($0) == Updates.parts(version) }
        if let m = manifest, same(m.version) { autoPrepare(); return }
        Task {
            guard let m = await fetchManifest(), same(m.version) else { Self.trace("manifest missing or not \(version)"); return }
            Self.trace("manifest \(m.version)")
            // A newer version while an older one was downloading or waiting (the app can run for weeks): that one is
            // dropped, or the screens would name one version and the quit would install the other.
            if let old = manifest, old != m, phase != .installing, task != nil || phase != .idle {
                Self.trace("dropping \(old.version) for \(m.version)"); cancel()
            }
            manifest = m
            autoPrepare()
        }
    }

    private func fetchManifest() async -> UpdateManifest? {
        var req = URLRequest(url: feed); req.timeoutInterval = 10; req.cachePolicy = .reloadIgnoringLocalCacheData
        guard let (data, resp) = try? await URLSession.shared.data(for: req), (resp as? HTTPURLResponse)?.statusCode == 200,
              let m = try? JSONDecoder().decode(UpdateManifest.self, from: data),
              Updates.newer(m.version, than: Updates.current), m.inapp != false,
              m.sha256.range(of: "^[0-9a-fA-F]{64}$", options: .regularExpression) != nil, m.size > 0, m.size < 200_000_000,
              let z = URL(string: m.zip), z.scheme == "https" || ["localhost", "127.0.0.1"].contains(z.host ?? "") else { return nil }
        if let need = m.min_macos {
            let p = Updates.parts(need)
            let v = OperatingSystemVersion(majorVersion: p.first ?? 0, minorVersion: p.count > 1 ? p[1] : 0, patchVersion: p.count > 2 ? p[2] : 0)
            if !ProcessInfo.processInfo.isOperatingSystemAtLeast(v) { return nil }
        }
        return m
    }

    // MARK: The background download, and what is remembered of a failure

    /// When a background download that failed for the network may be tried again (not kept across launches: a launch
    /// tries anyway).
    private var retryAfter: Date?

    /// The download for the quit-time install, started by itself once a version is known. It remembers what went wrong,
    /// so a failure is not repeated at every launch or left alone for weeks (review 27/11/2026):
    ///  - a download that failed for the network is tried again at a later update check, 6 hours on at the earliest
    ///    (the app can sit in the menu bar for weeks), never while the card shows the failure;
    ///  - a file that was not the manifest's (size or SHA-256) is not downloaded again for a day, unless the manifest changes;
    ///  - a version that could not be swapped in twice is left to the user: the Update button still tries, and its
    ///    failure names the website.
    private func autoPrepare() {
        guard auto, canSelfUpdate, let m = manifest else { return }
        if case .failed = phase, let r = retryAfter, Date() >= r, !showCard, task == nil { retryAfter = nil; phase = .idle }
        guard phase == .idle else { return }
        if swapFails(m.version) >= 2 { Self.trace("no background download: \(m.version) could not be swapped in twice"); return }
        if d.string(forKey: "upd-bad-sha") == m.sha256.lowercased(), let at = d.object(forKey: "upd-bad-at") as? Date,
           Date().timeIntervalSince(at) < 86400, Date() >= at {
            Self.trace("no background download: the file was not the manifest's less than a day ago"); return
        }
        prepare()
    }

    /// How many times the version `v` could not take this app's place ("version|count" in the settings).
    private func swapFails(_ v: String) -> Int {
        let a = (d.string(forKey: "upd-swap-fails") ?? "").split(separator: "|")
        return a.count == 2 && a[0] == v ? Int(a[1]) ?? 0 : 0
    }
    private func noteSwapFail(_ v: String) { d.set("\(v)|\(swapFails(v) + 1)", forKey: "upd-swap-fails") }

    /// What the update buttons do: the card when this copy can update itself, the browser download otherwise.
    func open() {
        if showsOneClick && manifest != nil { showMainWindow(); showCard = true }
        else { NSWorkspace.shared.open(Updates.download) }
    }

    // MARK: Download and check

    /// "Update and reopen" was pressed: install as soon as the download is checked.
    private var installWhenReady = false

    /// Downloads and checks the new version; ends in .ready or .failed. Nothing is replaced here.
    func prepare(thenInstall: Bool = false) {
        guard let m = manifest else { return }
        if let b = blocker {
            Self.trace("no self-update: \(b)")
            if thenInstall {   // only a Dev build gets here from the card (showsOneClick)
                phase = .failed(t("A Dev build does not update itself. Download the new version from the website.",
                                  "Bản Dev không tự cập nhật. Tải bản mới từ trang web."))
            }
            return
        }
        if thenInstall { installWhenReady = true }
        if phase == .ready { if installWhenReady { installNow() }; return }
        guard task == nil else { return }
        phase = .downloading(0)
        task = Task {
            let result = await download(m)
            // Cancelled (cancel()): this run owns nothing any more. The state, and a download started since, are left alone.
            guard !Task.isCancelled else { return }
            task = nil
            switch result {
            case .success(let app):
                staged = app; phase = .ready; Self.trace("ready \(m.version)")
                if installWhenReady { installNow() }
            case .failure(let e):
                Self.trace("failed: \(e.detail ?? e.text)")
                cleanStaging(); phase = .failed(e.text); installWhenReady = false
                retryAfter = e.retry ? Date().addingTimeInterval(6 * 3600) : nil
                if e.wrongFile { d.set(m.sha256.lowercased(), forKey: "upd-bad-sha"); d.set(Date(), forKey: "upd-bad-at") }
            }
        }
    }

    /// The card's main button.
    func install() {
        if case .failed = phase { phase = staged != nil ? .ready : .idle }   // a checked copy still waiting is not downloaded again
        prepare(thenInstall: true)
    }

    /// The card's "Later": the card closes; a download asked for by hand stops, one for the quit-time install goes on.
    func later() {
        installWhenReady = false; showCard = false
        if !auto, task != nil { cancel() }
    }

    /// Stops a download or a check in progress: the task is cancelled (download() passes that on to the work it started
    /// off the main thread, and touches nothing once cancelled) and its folder is deleted.
    func cancel() {
        task?.cancel(); task = nil; cleanStaging(); phase = .idle; installWhenReady = false
    }

    /// The value of work started off the main thread with Task.detached, which a cancel of the waiting task does not
    /// reach by itself: the download went on to the end after "Later", then reported a failure and deleted the folder
    /// of a download started since (review 27/11/2026).
    nonisolated private static func value<T: Sendable>(of work: Task<T, Error>) async throws -> T {
        try await withTaskCancellationHandler { try await work.value } onCancel: { work.cancel() }
    }

    /// `retry`: the network failed, a later try may work. `wrongFile`: what came was not the manifest's file.
    struct UpdateError: Error { let text: String; var detail: String? = nil; var retry = false; var wrongFile = false }

    private func download(_ m: UpdateManifest) async -> Result<URL, UpdateError> {
        let cancelled = UpdateError(text: t("Cancelled.", "Đã huỷ."))
        if Task.isCancelled { return .failure(cancelled) }
        guard let dir = newStagingDir() else {
            return .failure(UpdateError(text: t("Could not prepare the update.", "Không chuẩn bị được bản cập nhật.")))
        }
        stagingDir = dir; d.set(dir.path, forKey: "upd-staging")
        let zip = dir.appendingPathComponent("Tidymint.zip")
        // Through update.tidymint.app, which counts it as a download and sends on to the zip; straight to GitHub when
        // uncounted or the owner has not said yes to the counts (`Usage.on`).
        let direct = URL(string: m.zip)!
        var src = direct
        if Usage.on, direct.host == "github.com",
           let u = URL(string: "https://update.tidymint.app/get?from=\(Updates.current)&v=\(m.version)") { src = u }
        do {
            // Off the main thread: reading the stream byte by byte there took over a minute for 10 MB (test, 26/11/2026).
            let size = m.size, want = m.sha256.lowercased(), counted = src
            let ok = try await Self.value(of: Task.detached { () throws -> Bool in
                let progress: @Sendable (Double) -> Void = { f in Task { @MainActor in Updater.shared.setProgress(f) } }
                guard counted != direct else { return try await Self.fetch(direct, to: zip, size: size, progress: progress) == want }
                // Fallback (27/11/2026): when update.tidymint.app fails (down, not yet deployed with /get, a wrong
                // redirect), download straight from the manifest's GitHub link once. Only the count is lost; the size
                // and SHA-256 check decides either way.
                do {
                    if try await Self.fetch(counted, to: zip, size: size, progress: progress) == want { return true }
                    Self.trace("counted download not the expected file, trying GitHub")
                } catch is CancellationError { throw CancellationError() }
                catch {
                    if Task.isCancelled { throw CancellationError() }   // a cancelled connection ends in a URL error, not this one
                    Self.trace("counted download failed (\((error as? UpdateError)?.detail ?? error.localizedDescription)), trying GitHub")
                }
                try Task.checkCancellation()
                return try await Self.fetch(direct, to: zip, size: size, progress: progress) == want
            })
            try Task.checkCancellation()
            guard ok else { throw UpdateError(text: t("The download is not the expected file.", "File tải về không đúng."), detail: "sha256 or size", wrongFile: true) }
        } catch let e as UpdateError { return .failure(e) }
        catch is CancellationError { try? FileManager.default.removeItem(at: dir); return .failure(cancelled) }
        catch { return .failure(UpdateError(text: t("The download failed. Check your connection and try again.", "Tải về không được. Kiểm tra mạng rồi thử lại."),
                                             detail: "download: \(error.localizedDescription)", retry: true)) }

        phase = .verifying
        let out = dir.appendingPathComponent("new", isDirectory: true)
        let id = bundleID, current = Updates.current, want = m.version
        let check: Result<URL, UpdateError> = await Task.detached {
            let (dc, dt) = Self.run("/usr/bin/ditto", ["-x", "-k", zip.path, out.path])
            guard dc == 0 else {
                return .failure(UpdateError(text: t("Could not open the downloaded file.", "Không mở được file tải về."), detail: "ditto \(dc) \(dt.prefix(200))"))
            }
            try? FileManager.default.removeItem(at: zip)
            // One app, and a real folder: a link named like an app would be checked through to wherever it points,
            // and then the link itself would be what takes the app's place.
            let apps = ((try? FileManager.default.contentsOfDirectory(at: out, includingPropertiesForKeys: nil)) ?? []).filter { $0.pathExtension == "app" }
            guard apps.count == 1, let app = apps.first,
                  let rv = try? app.resourceValues(forKeys: [.isSymbolicLinkKey, .isDirectoryKey]),
                  rv.isSymbolicLink == false, rv.isDirectory == true else {
                return .failure(UpdateError(text: t("The download holds no app.", "File tải về không có app."), detail: "\(apps.count) apps, or not a folder"))
            }
            if let e = Self.verify(app, bundleID: id, version: want, current: current) { return .failure(UpdateError(text: e.0, detail: e.1)) }
            return .success(app)
        }.value
        // Cancelled while it was being checked: cancel() has moved on, so only this run's own folder is removed.
        if Task.isCancelled { try? FileManager.default.removeItem(at: dir); return .failure(cancelled) }
        return check
    }

    /// Where a download waits: Application Support/<app>/Update/<random>. Not the temporary folder: there macOS deletes
    /// every file not read for 3 days (dirhelper, each night) and leaves the folders, so a version that waited longer
    /// for the app to quit was swapped in as an empty shell (review 27/11/2026).
    private var updateRoot: URL { URL(fileURLWithPath: Stats.dir, isDirectory: true).appendingPathComponent("Update", isDirectory: true) }

    /// A new folder on the app's own volume, so the swap is a rename. When Application Support is on another volume
    /// than the app (a home folder on another disk), the system's replacement folder for the app's volume, as before.
    private func newStagingDir() -> URL? {
        let fm = FileManager.default
        _ = Stats.path   // creates the app's folder (and moves the one from before the rename) before anything is put in it
        let dir = updateRoot.appendingPathComponent(UUID().uuidString, isDirectory: true)
        if (try? fm.createDirectory(at: dir, withIntermediateDirectories: true, attributes: [.posixPermissions: 0o700])) != nil {
            var a = stat(), b = stat()
            if stat(dir.path, &a) == 0, stat(appURL.path, &b) == 0, a.st_dev == b.st_dev { return dir }
            try? fm.removeItem(at: dir)
        }
        return try? fm.url(for: .itemReplacementDirectory, in: .userDomainMask, appropriateFor: appURL, create: true)
    }

    fileprivate func setProgress(_ f: Double) { if case .downloading = phase { phase = .downloading(f) } }

    /// Streams `src` into `zip` in 64 KB pieces; returns the SHA-256 (hex), or "" when the size is not `size`.
    nonisolated private static func fetch(_ src: URL, to zip: URL, size: Int, progress: @escaping @Sendable (Double) -> Void) async throws -> String {
        var req = URLRequest(url: src); req.timeoutInterval = 30
        let (bytes, resp) = try await URLSession.shared.bytes(for: req)
        guard (resp as? HTTPURLResponse)?.statusCode == 200 else { throw UpdateError(text: t("The download failed.", "Tải về không được."), detail: "http \((resp as? HTTPURLResponse)?.statusCode ?? 0)", retry: true) }
        FileManager.default.createFile(atPath: zip.path, contents: nil)
        let h = try FileHandle(forWritingTo: zip); defer { try? h.close() }
        var buf = Data(); buf.reserveCapacity(1 << 16)
        var got = 0, shown = 0, sha = SHA256()
        for try await b in bytes {
            buf.append(b)
            if buf.count >= 1 << 16 {
                try Task.checkCancellation()
                sha.update(data: buf); try h.write(contentsOf: buf); got += buf.count; buf.removeAll(keepingCapacity: true)
                if got > size { return "" }
                if got - shown > 256 << 10 { shown = got; progress(Double(got) / Double(size)) }
            }
        }
        if !buf.isEmpty { sha.update(data: buf); try h.write(contentsOf: buf); got += buf.count }
        guard got == size else { return "" }
        return sha.finalize().map { String(format: "%02x", $0) }.joined()
    }

    /// nil when the app at `app` may replace this one, else what is wrong (shown to the user).
    nonisolated private static func verify(_ app: URL, bundleID: String, version: String, current: String) -> (String, String)? {
        let bad = t("The download is not an official Tidymint version, so it was not installed.",
                    "Bản tải về không phải bản chính thức của Tidymint nên không được cài.")
        if let why = signatureProblem(app, bundleID: bundleID) { return (bad, why) }
        // Notarized: Gatekeeper's own verdict on the copy, as it will judge it at launch.
        let (rc, text) = run("/usr/sbin/spctl", ["--assess", "--type", "execute", "-vv", app.path])
        guard rc == 0, text.contains("Notarized Developer ID") else { return (bad, "spctl \(rc) \(text.prefix(200))") }
        let info = NSDictionary(contentsOf: app.appendingPathComponent("Contents/Info.plist"))
        guard let v = info?["CFBundleShortVersionString"] as? String, v == version, Updates.newer(v, than: current) else {
            return (t("The download is not the expected version.", "Bản tải về không đúng phiên bản."), "version \(info?["CFBundleShortVersionString"] ?? "?")")
        }
        return nil
    }

    /// nil when every file of the app at `app` is as this team signed it (all architectures, nested code, strict), else
    /// what is wrong. Run once after the download and again just before the swap.
    nonisolated private static func signatureProblem(_ app: URL, bundleID: String) -> String? {
        var code: SecStaticCode?
        guard SecStaticCodeCreateWithPath(app as CFURL, SecCSFlags(), &code) == errSecSuccess, let code,
              let req = requirement(bundleID) else { return "no static code" }
        let flags = SecCSFlags(rawValue: SecCSFlags.RawValue(kSecCSCheckAllArchitectures | kSecCSStrictValidate | kSecCSCheckNestedCode))
        var err: Unmanaged<CFError>?
        let st = SecStaticCodeCheckValidityWithErrors(code, flags, req, &err)
        return st == errSecSuccess ? nil : "signature \(st) \(err.map { String(describing: $0.takeRetainedValue()) } ?? "")"
    }

    nonisolated private static func run(_ path: String, _ args: [String]) -> (Int32, String) {
        let p = Process(); p.executableURL = URL(fileURLWithPath: path); p.arguments = args
        let pipe = Pipe(); p.standardOutput = pipe; p.standardError = pipe
        do { try p.run() } catch { return (-1, "") }
        let data = pipe.fileHandleForReading.readDataToEndOfFile()
        p.waitUntilExit()
        return (p.terminationStatus, String(data: data, encoding: .utf8) ?? "")
    }

    // MARK: Install

    /// "Update and reopen" was pressed and the app was asked to quit for it (installOnQuit does the rest).
    private var reopenAfterQuit = false

    /// "Update and reopen": quit; the swap and the reopen happen in installOnQuit, when the quit is certain. Swapping
    /// first left the old app running from the staging folder whenever macOS refused the quit (an open dialog), with
    /// the new one started beside it a minute later (review 27/11/2026).
    func installNow() {
        guard phase == .ready else { prepare(thenInstall: true); return }
        installWhenReady = false
        // Checked here too, so that a copy that is no longer whole is said in the card and not found out while quitting.
        if let why = stagedProblem() { refuseStaged(why); return }
        reopenAfterQuit = true
        NSApp.terminate(nil)
        // Only reached when the quit did not happen: nothing was replaced, and the checked copy still waits.
        reopenAfterQuit = false
        Self.trace("quit refused, nothing replaced")
        phase = .failed(t("Tidymint could not quit. Close any open dialog, then try again.",
                          "Tidymint chưa thoát được. Đóng hộp thoại đang mở rồi thử lại."))
    }

    /// From applicationWillTerminate: install a checked update when the user asked for that ("Update and reopen", or
    /// "Install updates when Tidymint quits").
    func installOnQuit() {
        let reopen = reopenAfterQuit
        // What is written here (the notes for the next launch, the trace) is written as the process ends: saved now.
        defer { CFPreferencesAppSynchronize(kCFPreferencesCurrentApplication) }
        Self.trace("quit: auto \(auto), reopen \(reopen), phase \(phase)")
        guard auto || reopen, phase == .ready else { return }
        _ = swap()
        guard reopen else { return }
        // Also when the swap failed: the app the user asked to see again comes back, as it was.
        let pid = ProcessInfo.processInfo.processIdentifier
        let p = Process(); p.executableURL = URL(fileURLWithPath: "/bin/sh")
        // Only waits and opens; it changes no file, so being stopped half way (log out) is harmless.
        p.arguments = ["-c", "i=0; while kill -0 \(pid) 2>/dev/null && [ $i -lt 300 ]; do sleep 0.2; i=$((i+1)); done; /usr/bin/open \"$1\"",
                       "sh", appURL.path]
        try? p.run()
    }

    /// nil when the waiting copy is still as it was checked and newer than this app, else what is wrong. It was checked
    /// when it was downloaded, which can be days ago.
    private func stagedProblem() -> String? {
        guard let staged else { return "no waiting copy" }
        let v = NSDictionary(contentsOf: staged.appendingPathComponent("Contents/Info.plist"))?["CFBundleShortVersionString"] as? String
        return Self.signatureProblem(staged, bundleID: bundleID) ?? (v.map { Updates.newer($0, than: Updates.current) } == true ? nil : "version \(v ?? "?")")
    }

    /// The waiting copy is not installed and is thrown away; the next try downloads it again.
    private func refuseStaged(_ why: String) {
        Self.trace("not swapped, the waiting copy changed: \(why)")
        cleanStaging()
        phase = .failed(t("The downloaded version is no longer complete, so it was not installed. Try again.",
                          "Bản đã tải không còn nguyên vẹn nên không được cài. Hãy thử lại."))
    }

    /// The new app takes this app's place in one atomic rename; the old one goes to the staging folder.
    private func swap() -> Bool {
        guard let staged, let m = manifest else { return false }
        phase = .installing
        // Checked again just before the rename: nothing in the copy may have changed or gone missing since the download.
        if let why = stagedProblem() { noteSwapFail(m.version); refuseStaged(why); return false }
        let rc = renamex_np(staged.path, appURL.path, UInt32(RENAME_SWAP))
        guard rc == 0 else {
            let e = String(cString: strerror(errno)); Self.trace("swap failed: \(e)")
            noteSwapFail(m.version)
            phase = .failed(t("Could not replace the app (\(e)). Download it from the website instead.",
                              "Không thay được app (\(e)). Hãy tải bản mới từ trang web."))
            return false
        }
        // For the next launch: the notes to show, and the old copy to delete.
        if let data = try? JSONEncoder().encode(Notes(version: m.version, en: m.notes_en ?? [], vi: m.notes_vi ?? [])) {
            d.set(data, forKey: "upd-installed")
        }
        d.removeObject(forKey: "upd-swap-fails")
        self.staged = nil; Self.trace("swapped in \(m.version)")
        return true
    }

    private struct Notes: Codable { let version: String; let en: [String]; let vi: [String] }

    private func cleanStaging() {
        if let dir = stagingDir { try? FileManager.default.removeItem(at: dir) }
        stagingDir = nil; staged = nil; d.removeObject(forKey: "upd-staging")
    }

    /// At launch: delete what an earlier update left (the old app, a half download), and show the notes once after one.
    func launched() {
        // Testing with a local feed: read it now instead of waiting for the daily check (which asks the real server).
        if testFeed != nil {
            Task {
                guard let m = await fetchManifest() else { return }
                manifest = m; sharedVM.newVersion = m.version
                autoPrepare()
            }
        }
        // Nothing waits across a launch: whatever is in the update folder is the old app or a half download.
        try? FileManager.default.removeItem(at: updateRoot)
        if let p = d.string(forKey: "upd-staging") {
            // The other place a download can wait (newStagingDir): only a folder the system gave us for this purpose,
            // by its exact shape (…/TemporaryItems/NSIRD_…, no ".." left in it), never a path that merely contains those words.
            let u = URL(fileURLWithPath: p).standardizedFileURL
            if u.lastPathComponent.hasPrefix("NSIRD_"), u.deletingLastPathComponent().lastPathComponent == "TemporaryItems",
               u.path != appURL.path { try? FileManager.default.removeItem(at: u) }
            d.removeObject(forKey: "upd-staging")
        }
        if let data = d.data(forKey: "upd-installed"), let n = try? JSONDecoder().decode(Notes.self, from: data) {
            d.removeObject(forKey: "upd-installed")
            if n.version == Updates.current {
                justUpdated = UpdateManifest(version: n.version, zip: "", sha256: "", size: 0, notes_en: n.en, notes_vi: n.vi)
            }
        }
    }
}
