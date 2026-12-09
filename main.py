#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence SOL/USD price call for tomorrow (10 December 2026)
to /output/entry.txt.

The call is deterministic and self-contained: every number it cites comes
from the price anchors baked into this file (SOL's 9 December 2026 session),
so the program needs no network access and no input files.

Price anchors (9 Dec 2026, ~15:25 UTC, Binance/Coinbase):
  * Last price .......... ~$62.30
  * Day's range ......... $58.58 - $63.27 (open ~$59.70, +~4% on the day)
  * 7-day range ......... $55.27 - $72.42 (down ~12-14% on the week)
  * 7-day midpoint ...... ($55.27 + $72.42) / 2 = ~$63.85

The call: SOL taps $66 tomorrow. The mechanism is a perp short squeeze,
not generic "momentum": a break above today's $63.27 high forces perpetual
shorts to cover, and that forced buying carries price through the $63.85
seven-day midpoint, the level that flips the week's structure from
lower-highs to a reclaim. $66 is the next clean round level above it.
"""

import os
import sys

# --- Call construction -------------------------------------------------------

TARGET_LEVEL = "$66"
DAY = "tomorrow"
TODAYS_HIGH = "$63.27"
SEVEN_DAY_MIDPOINT = "$63.85"

CALL = (
    f"SOL taps {TARGET_LEVEL} {DAY} as perp shorts covering above "
    f"today's {TODAYS_HIGH} high chase the break through the "
    f"{SEVEN_DAY_MIDPOINT} seven-day midpoint."
)

# --- Output ------------------------------------------------------------------

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    text = CALL.strip()
    if not (1 <= len(text) <= 160) or not text.strip():
        print(f"error: call is {len(text)} chars, outside the 1-160 gate",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {output_path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
