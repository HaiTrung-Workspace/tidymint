// One rhythm for the app's repeating timers.
//
// Measured 22/12/2026 on a Mac nobody was touching: Tidymint woke it 6 times a second, 4 for a timer of 0.25 s
// and 2 for a timer of 0.5 s, each on its own beat. The timers of a
// second and more only rode along by luck. Two things bring that down to one wake-up a second:
// - Timers made here fire on one grid (multiples of their period on the Mac's uptime clock), so a timer of 0.5 s
//   fires at the very moment every second fire of a 0.25 s timer does, a 1 s timer with every fourth, and so on:
//   one wake-up serves them all.
// - `away` says nobody has touched the Mac for a while. The two fast timers then look once a second (their owners
//   decide) and return to their own pace with the first key or mouse move.
import AppKit

enum Pulse {
    /// The first fire of a timer of this period, on the uptime clock: the first moment of the period's own grid that
    /// is at least half a period away (so between half a period and one and a half from now).
    /// `soon`: the next moment of the grid, however near (at most one period from now). For a timer that replaces
    /// another one at a new pace, so the change of pace never makes a wait longer than the new period.
    static func firstFire(every: TimeInterval, uptime: TimeInterval, soon: Bool = false) -> TimeInterval {
        soon ? ((uptime / every).rounded(.down) + 1) * every : ((uptime + every / 2) / every).rounded(.up) * every
    }

    /// A repeating timer on the main run loop whose fires fall on the grid. The caller keeps it and invalidates it.
    static func timer(every: TimeInterval, tolerance: TimeInterval = 0, mode: RunLoop.Mode = .default, soon: Bool = false, _ block: @escaping (Timer) -> Void) -> Timer {
        let up = ProcessInfo.processInfo.systemUptime
        let tm = Timer(fire: Date(timeIntervalSinceNow: firstFire(every: every, uptime: up, soon: soon) - up), interval: every, repeats: true, block: block)
        tm.tolerance = tolerance
        RunLoop.main.add(tm, forMode: mode)
        return tm
    }

    /// With no key, click, scroll or mouse move for this long, nobody is at the Mac.
    static let awayAfter: TimeInterval = 30
    /// Seconds since the Mac last saw any input: from the hardware, or sent in by a program (a remote screen).
    /// Needs no permission.
    static func sinceInput() -> TimeInterval {
        guard let any = CGEventType(rawValue: ~0) else { return 0 }   // kCGAnyInputEventType
        return min(CGEventSource.secondsSinceLastEventType(.hidSystemState, eventType: any),
                   CGEventSource.secondsSinceLastEventType(.combinedSessionState, eventType: any))
    }
    static var away: Bool { sinceInput() >= awayAfter }
}

#if TIDYMINT_DEV   // self-tests are compiled into Dev builds only
// MARK: - Self-test (`--selftest pulse <out>`, Dev build)

extension Pulse {
    /// The grid by its arithmetic, then three real timers for three seconds: do the slower ones fire with the fast one?
    @MainActor static func selfTest() {
        var pass = 0, fail = 0
        func ok(_ c: Bool, _ w: String) { if c { pass += 1 } else { fail += 1 }; SelfTest.say((c ? "PASS " : "FAIL ") + w) }
        func onGrid(_ t: TimeInterval, _ every: TimeInterval) -> Bool { abs(t / every - (t / every).rounded()) < 1e-6 }
        var grid = true, wait = true, nested = true, soon = true
        for up in [0.0, 0.1249, 0.125, 0.126, 12.0, 12.3, 12.5, 12.5001, 12.9999, 86_399.99, 1_234_567.891] {
            for every in [0.25, 0.5, 1, 2, 5, 10, 60] {
                let f = firstFire(every: every, uptime: up)
                if !onGrid(f, every) { grid = false }
                if f - up < every / 2 - 1e-9 || f - up > every * 1.5 + 1e-9 { wait = false }
                if !onGrid(f, 0.25) { nested = false }
                let n = firstFire(every: every, uptime: up, soon: true)
                if !onGrid(n, every) || n - up <= 0 || n - up > every + 1e-9 { soon = false }
            }
        }
        ok(grid, "the first fire of a timer is a multiple of its period")
        ok(wait, "the first fire is half a period to one and a half periods away")
        ok(soon, "a timer made at a change of pace first fires on its grid too, and no more than one period away")
        ok(nested, "every fire of a timer of 0.5 s to 60 s is also a fire of the 0.25 s grid")
        let s = sinceInput()
        ok(s >= 0 && s.isFinite, "seconds since the last input on this Mac: \(String(format: "%.1f", s)), away \(away)")

        var fast: [TimeInterval] = [], half: [TimeInterval] = [], whole: [TimeInterval] = []
        func now() -> TimeInterval { ProcessInfo.processInfo.systemUptime }
        let timers = [timer(every: 0.25, mode: .common) { _ in fast.append(now()) },
                      timer(every: 0.5, tolerance: 0.1) { _ in half.append(now()) },
                      timer(every: 1, tolerance: 0.2) { _ in whole.append(now()) }]
        DispatchQueue.main.asyncAfter(deadline: .now() + 3.2) {
            timers.forEach { $0.invalidate() }
            func together(_ slow: [TimeInterval]) -> Bool { slow.allSatisfy { t in fast.contains { abs($0 - t) < 0.02 } } }
            ok(fast.count >= 11 && half.count >= 5 && whole.count >= 2, "in 3.2 s: \(fast.count) fires at 0.25 s, \(half.count) at 0.5 s, \(whole.count) at 1 s")
            ok(together(half) && together(whole), "each fire of the 0.5 s and of the 1 s timer comes with a fire of the 0.25 s timer")
            let off = fast.map { abs($0 / 0.25 - ($0 / 0.25).rounded()) * 0.25 }.max() ?? 1
            ok(off < 0.05, "the 0.25 s timer fires on the grid (furthest off: \(Int(off * 1000)) ms)")
            SelfTest.say("done \(pass) pass, \(fail) fail"); exit(0)
        }
    }
}
#endif
