#!/usr/bin/env python3
"""Runs `--selftest usage-quit` on a Dev build: the usage report a run owes, sent by a real quit of the app.

    TIDYMINT_DEV=1 BUNDLE_ID=<an id ending in .dev, not the one of the copy in Applications> ./build.sh
    python3 tools/usage-quit-test.py [--no-window] [scenario ...]

Each scenario starts build/Tidymint.app against backend/update-dev-server.mjs on this Mac (nothing goes to
update.tidymint.app, and the counts live in a settings suite of their own), lets it quit, and checks what the server
received, how long the quit took, what stayed in the suite and that the updater's quit step still ran.
The `window` scenario puts a small window on the screen for about three seconds. Exit code 1 when a check fails."""
import sys, os, time, json, subprocess, urllib.request, signal, plistlib, tempfile, datetime

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(REPO, "build", "Tidymint.app")
PORT = 8792; BASE = f"http://127.0.0.1:{PORT}"; SUITE = "tidymint.selftest.usagequit"
ALL = ["menu", "main-queue", "external", "sigterm", "slow", "offline", "window"]
UNDO = 11   # place of "undo" in ACT_KEYS (backend/update-worker.js): counted after the check, so it proves what the quit sent

def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True); return (r.stdout + r.stderr).strip()
def get(path):
    try: return urllib.request.urlopen(BASE + path, timeout=3).read().decode()
    except Exception as e: return f"ERR {e}"

def scenario(name, bid, outdir):
    how = "external" if name == "sigterm" else name
    out = os.path.join(outdir, name + ".txt")
    stamp = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} before usage-quit {name}"
    sh("defaults", "write", bid, "upd-trace", "-array-add", stamp)   # the trace skips a line equal to its last one
    subprocess.run(["open", "-n", "-g", APP, "--args", "--selftest", "usage-quit", BASE, how, out])
    def val(k):
        try: lines = open(out).read().splitlines()
        except FileNotFoundError: return None
        return next((l[len(k) + 1:] for l in lines if l.startswith(k + " ")), None)
    end = time.time() + 25
    while time.time() < end and not val("t0"): time.sleep(0.02)
    if not val("t0"): return [("reached the quit", False, "see " + out)]
    pid, t0 = int(val("pid")), float(val("t0"))
    if how == "external":
        time.sleep(0.3); t0 = time.time()
        if name == "sigterm": os.kill(pid, signal.SIGTERM)
        else: sh("osascript", "-l", "JavaScript", "-e",   # a quit request from outside, to this process only
                 f'ObjC.import("AppKit"); $.NSRunningApplication.runningApplicationWithProcessIdentifier({pid}).terminate')
    took = None
    while time.time() < t0 + 12:
        try: os.kill(pid, 0)
        except ProcessLookupError: took = time.time() - t0; break
        time.sleep(0.005)
    if took is None: return [("the app quit", False, f"pid {pid} still runs after 12 s")]
    if name in ("slow", "window"): time.sleep(2.3)
    time.sleep(0.3)
    pts = json.loads(get("/fake/points"))
    usage = [p for p in pts if p["blobs"][0] == "usage"]; acts = [p for p in pts if p["blobs"][0] == "acts"]
    kept = "usage.days" in sh("defaults", "read", SUITE)
    trace = sh("defaults", "read", bid, "upd-trace").splitlines()
    ran = any("quit:" in l for l in trace[max(i for i, l in enumerate(trace) if stamp in l):]) if any(stamp in l for l in trace) else False
    sent = len(usage) == 1 and len(acts) == 1 and acts[0]["doubles"][UNDO] == 1
    c = []
    if name in ("menu", "main-queue", "external"):
        c += [("one report, with the count made after the check", sent, f"{len(usage)} usage, {len(acts)} acts"),
              ("nothing kept for a second send", not kept, ""), (f"quit took {took:.2f} s (under 1 s)", took < 1.0, "")]
    elif name == "sigterm":
        c += [("killed: nothing sent", not usage, ""), ("killed: the counts stay for the next check", kept, "")]
    elif name == "offline":
        c += [("no network: nothing sent", not usage, ""), ("no network: the counts stay", kept, ""), (f"quit took {took:.2f} s (under 1 s)", took < 1.0, "")]
    else:
        c += [("slow server: the report arrived", sent, f"{len(usage)} usage"), ("slow server: nothing kept for a second send", not kept, ""),
              (f"slow server: quit took {took:.2f} s (the 1.5 s wait, not the server's 2 s)", 1.3 < took < 1.9, "")]
    if name == "window":
        try: w = open(out + ".windows").read()
        except FileNotFoundError: w = "no window report"
        c.append(("the window is off the screen while the quit waits", w.endswith("into it 0") and "before the quit 1" in w, w))
    if name != "sigterm": c.append(("the updater's quit step ran after the send", ran, ""))
    return c

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    names = args or [n for n in ALL if not (n == "window" and "--no-window" in sys.argv)]
    bid = plistlib.load(open(os.path.join(APP, "Contents", "Info.plist"), "rb")).get("CFBundleIdentifier", "")
    if not bid.endswith(".dev"): sys.exit(f"build/Tidymint.app is not a Dev build ({bid}): self-tests only run on one")
    node = None
    if get("/fake/points").startswith("ERR"):
        node = subprocess.Popen(["node", "backend/update-dev-server.mjs", str(PORT)], cwd=REPO, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
    outdir = tempfile.mkdtemp(prefix="tidymint-usage-quit-"); bad = 0
    try:
        for n in names:
            for what, ok, note in scenario(n, bid, outdir):
                bad += not ok; print(f"{'PASS' if ok else 'FAIL'} {n}: {what}" + (f"  [{note}]" if note and not ok else ""))
        subprocess.run(["open", "-n", "-g", APP, "--args", "--selftest", "usage-quit", BASE, "cleanup", os.path.join(outdir, "cleanup.txt")])
        time.sleep(1.5)
    finally:
        if node: node.terminate()
    print(f"result {'FAIL ' + str(bad) if bad else 'PASS'} ({outdir})"); sys.exit(1 if bad else 0)

if __name__ == "__main__": main()
