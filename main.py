"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the tournament-winning one-sentence ETH call for the next trading
day (Thu Dec 10, 2026) to /output/entry.txt.

Catalyst check: the US Bureau of Labor Statistics publishes November CPI on
Thu Dec 10, 2026 at 8:30 AM ET (BLS release schedule) — a dated, checkable
event, the day after the Fed's Dec 9 decision. Target $1,470 (+3.5% vs spot)
sits just above the 24h high $1,463.90; invalidation $1,400 sits below the
24h low $1,407.66, a genuine structural break rather than intraday noise.

Winner of a 7-candidate pairwise tournament judged on the competition's own
criteria (direction + one checkable catalyst + one exact invalidation level,
no hedging, internally consistent). Anchored to live spot verified 9 Dec 2026:
ETH $1,419.96, 24h range $1,407.66-$1,463.90. All 8 Hermes candidates were
disqualified: they assumed ETH ~$2,980-$3,500, +110% to +147% above spot.
"""

import os

ENTRY = (
    "ETH rallies to $1,470 tomorrow as a cooler-than-expected November CPI "
    "at 8:30 AM ET fuels rate-cut bets, invalidated if ETH falls below $1,400."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
