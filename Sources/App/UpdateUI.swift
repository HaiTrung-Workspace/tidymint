import SwiftUI
import AppKit

// The update card and the "Updated to" card (Core/Updater.swift does the work).
// An overlay in the main window, not a .sheet: an open sheet makes macOS refuse Quit, and the quit-time install needs Quit.

/// Whether a card is up over the main window: the update card, or one from private code (the Mint introduction sets `other`).
@MainActor final class CardCover: ObservableObject {
    static let shared = CardCover()
    @Published var other = false
}

/// The window under any card: switched off, faded and hidden from accessibility while one is up. The Liquid Glass
/// sidebar draws above a dimming overlay, and clicks or VoiceOver reached the window's buttons through it (the Scan
/// button, tests 26/11/2026). One place for every card: an .accessibilityHidden(false) in an outer modifier undid an
/// inner one, and hiding from outside the cards hid the cards too. Applied in Root before the cards' own overlays.
struct CoverHost: ViewModifier {
    @ObservedObject private var up = Updater.shared
    @ObservedObject private var cover = CardCover.shared
    func body(content: Content) -> some View {
        let on = (up.showCard && up.manifest != nil) || cover.other
        content.disabled(on).opacity(on ? 0.45 : 1).accessibilityHidden(on)
    }
}

struct UpdateHost: ViewModifier {
    @ObservedObject private var up = Updater.shared
    func body(content: Content) -> some View {
        content
            .overlay {
                if up.showCard && up.manifest != nil {
                    ZStack {
                        Color.black.opacity(0.4).ignoresSafeArea().contentShape(Rectangle()).onTapGesture {}
                        UpdateCard()
                            .clipShape(RoundedRectangle(cornerRadius: 14, style: .continuous))
                            .shadow(color: .black.opacity(0.35), radius: 24, y: 8)
                    }
                    .transition(.opacity)
                }
            }
            .animation(.easeOut(duration: 0.18), value: up.showCard)
    }
}

struct UpdateCard: View {
    @ObservedObject private var up = Updater.shared
    var body: some View {
        let m = up.manifest
        VStack(alignment: .leading, spacing: 0) {
            Text(t("Tidymint \(m?.version ?? "") is ready", "Đã có Tidymint \(m?.version ?? "")"))
                .font(.system(size: fs(20), weight: .bold)).foregroundColor(Theme.text)
            Text(t("You have \(Updates.current). Tidymint downloads the new version and opens again.",
                   "Bạn đang dùng \(Updates.current). Tidymint tải bản mới rồi tự mở lại."))
                .font(.system(size: fs(13))).foregroundColor(Theme.sub).fixedSize(horizontal: false, vertical: true)
                .padding(.top, 6)
            if let notes = m?.notes, !notes.isEmpty {
                VStack(alignment: .leading, spacing: 6) {
                    ForEach(notes.prefix(5), id: \.self) { n in
                        HStack(alignment: .firstTextBaseline, spacing: 8) {
                            Circle().fill(Theme.brandMint).frame(width: 5, height: 5).offset(y: -2)
                            Text(n).font(.system(size: fs(12))).foregroundColor(Theme.text).fixedSize(horizontal: false, vertical: true)
                        }
                    }
                }
                .padding(12).frame(maxWidth: .infinity, alignment: .leading)
                .background(RoundedRectangle(cornerRadius: 10, style: .continuous).fill(Theme.card))
                .padding(.top, 14)
            }
            TextLink(t("Everything in this version", "Xem đầy đủ các thay đổi"), size: 11) {
                NSWorkspace.shared.open(URL(string: t("https://tidymint.app/changelog/", "https://tidymint.app/vi/lich-su-cap-nhat/"))!)
            }.padding(.top, 8)
            status.padding(.top, 14)
            HStack {
                Spacer()
                GhostButton(title: t("Later", "Để sau"), action: { up.later() }, compact: true)
                PrimaryButton(title: t("Update and reopen", "Cập nhật và mở lại"), action: { up.install() },
                              disabled: busy, compact: true)
            }.padding(.top, 16)
        }
        .padding(24)
        .frame(width: 500 * uiScale)
        .background(ThemeBackdrop())
        .preferredColorScheme(Theme.p.light ? .light : .dark)
    }

    private var busy: Bool {
        switch up.phase { case .downloading, .verifying, .installing: return true; default: return false }
    }

    @ViewBuilder private var status: some View {
        switch up.phase {
        case .idle, .ready: EmptyView()
        case .downloading(let f):
            VStack(alignment: .leading, spacing: 4) {
                ProgressView(value: f).tint(Theme.brandMint)
                Text(t("Downloading \(Int(f * 100))%", "Đang tải \(Int(f * 100))%")).font(.system(size: fs(11))).foregroundColor(Theme.sub)
            }
        case .verifying:
            HStack(spacing: 8) {
                ProgressView().controlSize(.small)
                Text(t("Checking the new version…", "Đang kiểm tra bản mới…")).font(.system(size: fs(11))).foregroundColor(Theme.sub)
            }
        case .installing:
            Text(t("Installing…", "Đang cài…")).font(.system(size: fs(11))).foregroundColor(Theme.sub)
        case .failed(let e):
            VStack(alignment: .leading, spacing: 4) {
                Text(e).font(.system(size: fs(12))).foregroundColor(Theme.warn).fixedSize(horizontal: false, vertical: true)
                TextLink(t("Download from the website", "Tải từ trang web"), size: 11) { NSWorkspace.shared.open(Updates.download) }
            }
        }
    }
}

/// Once, on the first launch after an update: what is new. Closed with its button.
struct JustUpdatedCard: View {
    @ObservedObject private var up = Updater.shared
    var body: some View {
        if let j = up.justUpdated {
            VStack(alignment: .leading, spacing: 8) {
                HStack {
                    Label(t("Updated to Tidymint \(j.version)", "Đã lên Tidymint \(j.version)"), systemImage: "checkmark.circle")
                        .font(.system(size: fs(13), weight: .semibold)).foregroundColor(Theme.text)
                    Spacer()
                    Button { up.justUpdated = nil } label: { Image(systemName: "xmark").font(.system(size: fs(11))).foregroundColor(Theme.sub) }
                        .buttonStyle(.plain).accessibilityLabel(t("Close", "Đóng"))
                }
                ForEach(j.notes.prefix(5), id: \.self) { n in
                    HStack(alignment: .firstTextBaseline, spacing: 8) {
                        Circle().fill(Theme.brandMint).frame(width: 5, height: 5).offset(y: -2)
                        Text(n).font(.system(size: fs(12))).foregroundColor(Theme.text).fixedSize(horizontal: false, vertical: true)
                    }
                }
            }
            .padding(14).frame(maxWidth: 620, alignment: .leading)
            .background(RoundedRectangle(cornerRadius: 12, style: .continuous).fill(Theme.card))
        }
    }
}

/// What the consent card and the Settings switch show; changed only through `set` (`Usage.setConsent`).
@MainActor final class UsageConsent: ObservableObject {
    static let shared = UsageConsent()
    @Published private(set) var answer: Bool? = Usage.consent
    var asks: Bool { answer == nil && Usage.asks }
    func set(_ yes: Bool, from: String) { Usage.setConsent(yes, from: from); answer = yes }
    /// Self-test only: read the answer again after the settings were switched.
    func reload() { answer = Usage.consent }
}

/// At the top of Clean Now until answered (13/12/2026): may Tidymint send its usage counts? Nothing goes before a yes.
/// Changing the words below: change `Usage.consentVersion` too, so everyone is asked again about the new words.
struct UsageConsentCard: View {
    @ObservedObject private var c = UsageConsent.shared
    var body: some View {
        if c.asks {
            VStack(alignment: .leading, spacing: 8) {
                Label(t("Share usage counts?", "Gửi số liệu sử dụng?"), systemImage: "chart.bar")
                    .font(.system(size: fs(13), weight: .semibold)).foregroundColor(Theme.text)
                Text(t("Tidymint can send a few counts with its daily update check: which pages and tools you use, and how often you clean. No file names, nothing from inside your files, nothing that says who you are. Nothing goes until you choose.",
                       "Tidymint có thể gửi vài con số cùng lần kiểm bản mới mỗi ngày: bạn dùng trang và công cụ nào, dọn mấy lần. Không tên file, không nội dung file, không gì cho biết bạn là ai. Chưa chọn thì không gửi gì."))
                    .font(.system(size: fs(12))).foregroundColor(Theme.sub).fixedSize(horizontal: false, vertical: true)
                HStack(spacing: 10) {
                    TextLink(t("What is sent", "Gửi những gì"), url: URL(string: Backend.privacyURL)!)
                    Spacer()
                    GhostButton(title: t("Don't send", "Không gửi"), action: { c.set(false, from: "card") }, compact: true)
                    PrimaryButton(title: t("Send", "Gửi"), action: { c.set(true, from: "card") }, compact: true)
                }.padding(.top, 2)
            }
            .padding(14).frame(maxWidth: 620, alignment: .leading)
            .background(RoundedRectangle(cornerRadius: 12, style: .continuous).fill(Theme.card))
        }
    }
}

/// The words on the "new version" lines (home, menu bar, Settings).
enum UpdateText {
    @MainActor static func line(_ v: String) -> String {
        let up = Updater.shared
        if !up.showsOneClick || up.manifest == nil { return t("Tidymint \(v) is available. Download", "Đã có Tidymint \(v). Tải về") }
        if up.auto && up.phase == .ready { return t("Tidymint \(v) installs when you quit. Install now", "Tidymint \(v) sẽ được cài khi thoát app. Cài ngay") }
        return t("Tidymint \(v) is available. Update", "Đã có Tidymint \(v). Cập nhật")
    }
}

/// The one-line "new version" button (home page, menu bar window); `menu` gives the menu bar window's look.
struct UpdateLineButton: View {
    let version: String
    var menu = false
    @ObservedObject private var up = Updater.shared
    var body: some View {
        Button { up.open() } label: {
            if menu {
                Label(UpdateText.line(version), systemImage: "arrow.down.circle")
                    .font(.system(size: fs(12), weight: .medium)).foregroundColor(Theme.brandMint)
            } else {
                Label(UpdateText.line(version), systemImage: "arrow.down.circle")
                    .font(.system(size: fs(12), weight: .medium)).foregroundColor(Theme.text)
                    .padding(.horizontal, 12).padding(.vertical, 6).background(Capsule().fill(Theme.ink.opacity(0.12)))
            }
        }.buttonStyle(.plain)
    }
}
