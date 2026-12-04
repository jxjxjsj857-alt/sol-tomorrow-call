#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes a single 203-character SOL price call for tomorrow (5 December 2026):
a tight forecast range, the market thesis behind it, and a checkable
invalidation level. Deterministic, standard library only, no network access.

Call, written at 2026-12-04 ~17:50 CST with SOL at $66.76 (Gate.io):
24h high $70.91, 24h low $62.30, +2.04% over 24h.
"""
import os
import re

# Market levels behind the call (Gate.io, 2026-12-04 ~17:50 CST).
DAY_LOW = 62.30       # 24h low: the level the bounce started from
DAY_HIGH = 70.91      # 24h high: where the bounce stalled
FORECAST_LO = 62      # forecast range for tomorrow's close
FORECAST_HI = 64
INVALIDATION = 71     # call is wrong if SOL closes above this

ENTRY = (
    "SOL closes tomorrow at $62\u2013$64: the bounce off today's $62.30 low "
    "stalled at $70.91, and with sellers reloading into every rally the "
    "downtrend stays intact below $71. Invalidated if SOL closes above $71."
)


def validate_entry():
    """Check the entry text stays consistent with the named levels.

    Guards against a stale or mistyped number: the forecast range must sit
    inside the day's range, the invalidation must sit above the forecast
    range, and every level named in the text must match its constant.
    """
    if not FORECAST_LO <= FORECAST_HI:
        raise SystemExit("forecast range is inverted")
    if not INVALIDATION > FORECAST_HI:
        raise SystemExit("invalidation must sit above the forecast range")
    if not FORECAST_LO <= DAY_LOW <= FORECAST_HI:
        raise SystemExit("forecast range must bracket the day's low")
    if not FORECAST_HI < DAY_HIGH:
        raise SystemExit("forecast range must sit below the stalled high")
    m = re.search(r"\$(\d+)\u2013\$(\d+)", ENTRY)
    if not m or (int(m.group(1)), int(m.group(2))) != (FORECAST_LO, FORECAST_HI):
        raise SystemExit("entry range does not match FORECAST_LO/FORECAST_HI")
    m = re.search(r"closes above \$(\d+)", ENTRY)
    if not m or int(m.group(1)) != INVALIDATION:
        raise SystemExit("entry invalidation does not match INVALIDATION")
    for level in (DAY_LOW, DAY_HIGH):
        if f"${level:.2f}" not in ENTRY:
            raise SystemExit(f"entry is missing the ${level:.2f} level")


def main():
    validate_entry()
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
