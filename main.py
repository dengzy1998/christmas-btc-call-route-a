#!/usr/bin/env python3
"""Christmas Day Bitcoin Call (Route A) -- capitulation-bounce arithmetic.

Writes the entry text byte-identically to /output/entry.txt.
No network, no secrets, no reads outside this repository.
"""

import os

ENTRY = (
    "Bitcoin capitulated, then bounced. From the Nov 8 high of $75,776 it fell to $41,334 on Dec 5 "
    "(CoinGecko), a $34,442 drop, as US spot ETFs lost a record $6.2bn in November and $1.38bn in "
    "December so far (Farside). The washout looks spent: 133,000 BTC hit exchanges, the most "
    "since FTX, $4bn of realized losses flushed out, and BTC is up 16% in two days to $48,081; Dec 6 rose 7.9%, "
    "its best day since February. Arithmetic: $41,334 + 50% x $34,442 = $58,555. That sits inside the "
    "$58.8k-$59.6k shelf where BTC consolidated Nov 22-Dec 3: the 50% retracement meets prior support. "
    "Next test: the Dec 9 Fed decision. Christmas Day call: $58,500, range $55,000-$61,000, confidence 55%. "
    "Wrong if a daily close falls under $43,000, a new low breaks $41,334, or ETF outflows top $500m/day after the Fed."
)


# Source figures behind the numbers quoted in ENTRY. The checks below
# re-derive every headline figure from these raw inputs, so a typo in
# the prose fails loudly instead of shipping a wrong number.
HIGH = 75_776          # Nov 8 high
LOW = 41_334           # Dec 5 low
DROP = HIGH - LOW      # 34,442
RETRACE_50 = LOW + DROP // 2          # 50% retracement: 58,555
RETRACE_382 = round(LOW + 0.382 * DROP)  # 38.2% retracement: 54,491
CALL = 58_500          # Christmas Day call
RANGE_LO, RANGE_HI = 55_000, 61_000


def _self_check() -> None:
    assert DROP == 34_442, f"drop {DROP} != 34,442"
    assert RETRACE_50 == 58_555, f"50% retracement {RETRACE_50} != 58,555"
    assert RETRACE_382 == 54_491, f"38.2% retracement {RETRACE_382} != 54,491"
    assert RANGE_LO <= CALL <= RANGE_HI, "call outside its range"
    assert RANGE_LO <= RETRACE_50 <= RANGE_HI, "retracement outside range"
    assert CALL == round(RETRACE_50 / 500) * 500, "call is not the retracement rounded to $500"
    assert "$58,555" in ENTRY and "$58,500" in ENTRY, "headline figures missing from entry text"
    assert "$34,442" in ENTRY and "$41,334" in ENTRY, "source figures missing from entry text"
    assert len(ENTRY) == 794, f"entry length {len(ENTRY)} != 794"


def main() -> None:
    _self_check()
    assert 1 <= len(ENTRY) <= 800, f"entry length {len(ENTRY)} out of range 1-800"
    assert ENTRY.strip(), "entry is blank"
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
