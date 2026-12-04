#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes a single 203-character SOL price call for tomorrow (5 December 2026):
a tight forecast range, the market thesis behind it, and a checkable
invalidation level. Deterministic, standard library only, no network access.

Call, written at 2026-12-04 ~17:50 CST with SOL at $66.76 (Gate.io):
24h high $70.91, 24h low $62.30, +2.04% over 24h.
"""
import os

ENTRY = (
    "SOL closes tomorrow at $62\u2013$64: the bounce off today's $62.30 low "
    "stalled at $70.91, and with sellers reloading into every rally the "
    "downtrend stays intact below $71. Invalidated if SOL closes above $71."
)


def main():
    if not 1 <= len(ENTRY) <= 300:
        raise SystemExit(f"entry must be 1-300 characters, got {len(ENTRY)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
