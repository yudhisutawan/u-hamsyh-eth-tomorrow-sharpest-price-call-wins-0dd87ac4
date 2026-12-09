# ETH Tomorrow: Sharpest Price Call Wins

[![Competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/yudhisutawan/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/yudhisutawan/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

One-sentence ETH call for the next trading day (Thu Dec 10, 2026), written by `main.py`
(stdlib only) to `/output/entry.txt`:

> ETH rallies to $1,470 tomorrow as a cooler-than-expected November CPI at 8:30 AM ET fuels rate-cut bets, invalidated if ETH falls below $1,400.

The call won a 7-candidate pairwise tournament judged on the competition's own criteria
(direction + one checkable catalyst + one exact invalidation level). It is anchored to live
spot verified 9 Dec 2026: ETH $1,419.96, 24h range $1,407.66–$1,463.90. The catalyst is the
US November CPI release, Thu Dec 10, 2026 at 8:30 AM ET (BLS schedule). See `CANDIDATES.md`
for the full tournament — all 8 Hermes candidates were disqualified for assuming ETH
≈ $2,980–$3,500, over 110% above live spot.

Run: `python3 -S -P main.py` (writes `/output/entry.txt`, 143 characters).
