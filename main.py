"""Bitcoin Price Call entry: writes one 280-char forecast to entry.txt.

Deterministic, no network, stdlib only. The forecast is a single
specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
with the reasoning that produces it and the invalidation level.

The number is derived in code from the live market facts at build time
(5 Dec 2026 ~04:00 UTC, BTC ~$44.2k after rebounding from the $41,541
flash-crash low; 4 Dec: open $52,853, low $42,000, close $45,500):
the 38.2% Fibonacci retracement of the $52,853 -> $41,541 crash range
lands at $45,862, just above the $45,500 overnight close that acts as
the magnet. The call is invalid if the $41,541 low breaks again.
"""

import os
import shutil

# Evidence -> number: 38.2% retracement of the crash range.
CRASH_HIGH = 52853
CRASH_LOW = 41541
OVERNIGHT_CLOSE = 45500
TARGET_PRICE = CRASH_LOW + round(0.382 * (CRASH_HIGH - CRASH_LOW))
assert TARGET_PRICE == 45862

ENTRY = (
    f"BTC ${TARGET_PRICE:,} at 21:00 WIB, 5 Dec 2026. After the "
    f"${CRASH_LOW:,} flash-crash low, buyers reclaimed $44k; the 38.2% "
    f"retracement of the ${CRASH_HIGH:,}->${CRASH_LOW:,} drop lands at "
    f"${TARGET_PRICE:,}, just above the ${OVERNIGHT_CLOSE:,} close. "
    f"Invalid if ${CRASH_LOW:,} breaks again."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the contents of the output dir, never the dir itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars"
    text.encode("utf-8")
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
