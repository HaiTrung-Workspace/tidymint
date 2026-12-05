#!/usr/bin/env python3
"""Write docs/update.json, the manifest the app's one-click update reads (Sources/Core/Updater.swift).

Usage: python3 tools/update-manifest.py <Tidymint.zip> [--version X.Y.Z] [--min-macos 14.0] [--out docs/update.json]

The zip must be the exact file attached to the GitHub release as Tidymint.zip (notarized, stapled): the app checks
its size and SHA-256 before it unzips anything. The notes are the first five lines of that version in
tools/changelog.py (both languages). Push update.json together with version.txt, and only after the release is public
and https://github.com/HaiTrung-Workspace/tidymint/releases/download/v<version>/Tidymint.zip downloads.
Set "inapp": false by hand (no new release needed) to send every copy back to the browser download.
"""
import argparse, hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from changelog import RELEASES  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("zip")
    ap.add_argument("--version", default=open(os.path.join(ROOT, "VERSION")).read().strip())
    ap.add_argument("--min-macos", default="14.0")
    ap.add_argument("--out", default=os.path.join(ROOT, "docs", "update.json"))
    a = ap.parse_args()

    rel = next((r for r in RELEASES if r["ver"] == a.version), None)
    if rel is None:
        sys.exit("STOP: no entry for %s in tools/changelog.py" % a.version)
    data = open(a.zip, "rb").read()
    out = {
        "version": a.version,
        "zip": "https://github.com/HaiTrung-Workspace/tidymint/releases/download/v%s/Tidymint.zip" % a.version,
        "sha256": hashlib.sha256(data).hexdigest(),
        "size": len(data),
        "min_macos": a.min_macos,
        "inapp": True,
        "notes_en": rel["en"][:5],
        "notes_vi": rel["vi"][:5],
    }
    with open(a.out, "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("wrote %s: %s, %d bytes, sha256 %s" % (a.out, a.version, len(data), out["sha256"]))


if __name__ == "__main__":
    main()
