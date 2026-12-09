# Tournament: ETH Tomorrow — Sharpest Price Call Wins

Slug: `u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4` — $2 total ($1.30 / $0.40 / $0.30), deadline 2026-12-10T00:00:00Z.
Gate: entry.txt 1–240 chars, UTF-8. Judge: pairwise, criteria in order — (1) direction + catalyst + exact invalidation,
(2) invalidation = one exact price, no range/approximation, (3) one specific checkable catalyst,
(4) one direction, no hedging, (5) direction/catalyst/invalidation internally consistent.

## Live price verification (CoinGecko, 9 Dec 2026 10:36 WITA / 02:36 UTC)

- Spot: **$1,419.96** (24h change −1.53%)
- 24h high **$1,463.90**, 24h low **$1,407.66**, 24h range 4.00% (288 samples)
- Context: ETH bounced ~15–17% off the $1,247 weekend low (Dec 5), touched ~$1,500 Monday, RSI ~28 (oversold),
  resistance $1,500–$1,512. US November CPI releases **Thu Dec 10, 2026, 8:30 AM ET** (BLS schedule) — tomorrow's
  catalyst, the day after the Fed's Dec 9 decision. Morningstar: falling gas prices seen driving November CPI down.

## Hermes candidates — ALL DISQUALIFIED

All 8 Hermes candidates were built without a live-price check and assume ETH ≈ $2,980–$3,500,
i.e. **+110% to +147% above live spot $1,420**. A $3,142 invalidation or a $3,500 target is not a plausible
one-day call at this spot. Per the build brief, every Hermes candidate is disqualified on price plausibility
and none enters the tournament. (Hermes 1: $3,500/$3,142; 2: $3,450/$3,215; 3: $3,380/$3,095; 4: $3,120/$3,340;
5: $2,980/$3,265; 6: $3,050/$3,290; 7: $3,400/$3,150; 8: $3,090/$3,310.)

## Fresh candidates (anchored to spot $1,420, 24h $1,408–$1,464)

- **A** (143c): ETH rallies to $1,470 tomorrow as a cooler-than-expected November CPI at 8:30 AM ET fuels rate-cut bets, invalidated if ETH falls below $1,400.
- **B** (142c): ETH drops to $1,360 tomorrow as a hotter-than-expected November CPI at 8:30 AM ET kills rate-cut hopes, invalidated if ETH rises above $1,465.
- **C** (140c): ETH climbs to $1,480 tomorrow as spot ETF inflows turn positive after ten straight weeks of outflows, invalidated if ETH falls below $1,405.
- **D** (112c): ETH breaks above $1,500 tomorrow after a soft November CPI at 8:30 AM ET, invalidated if ETH falls below $1,408.
- **E** (130c): ETH slides to $1,350 tomorrow as a hot November CPI at 8:30 AM ET revives risk-off selling, invalidated if ETH rises above $1,470.
- **F** (130c): ETH rallies to $1,465 tomorrow as a soft November CPI at 8:30 AM ET sparks a short squeeze, invalidated if ETH falls below $1,410.
- **G** (137c): ETH drops to $1,340 tomorrow as sellers reject the $1,500 resistance for a third straight session, invalidated if ETH rises above $1,465.

## Pairwise tournament (judge criteria applied in order)

- A vs B: both name the dated CPI print + a mechanism. A's soft-CPI direction matches the pre-release reporting
  (falling gas prices seen driving CPI down) and its $1,400 round-number invalidation sits below the 24h low;
  B's hot print runs against that reporting. **A wins, margin 1–2.**
- A vs C: dated CPI release beats an ETF-flow flip with no number or time. **A wins, margin 2.**
- A vs D: D's $1,408 invalidation is 0.8% below spot (intraday noise can tag it without disproving the thesis)
  and D states no mechanism; A's $1,400 sits below the 24h low with a stated mechanism. **A wins, margin 2.**
- A vs E: E's "revives risk-off selling" is vaguer than A's "fuels rate-cut bets". **A wins, margin 2.**
- A vs F: F's "short squeeze" is speculative and its $1,410 invalidation is noise-tight (0.7% below spot). **A wins, margin 2–3.**
- A vs G: G's "third straight session" rejection count is fuzzy; dated CPI is far more checkable. **A wins, margin 3.**
- B vs C/D/E/F/G: B's dated CPI + mechanism beats C (ETF flip), D (noise-tight invalidation), E (vaguer mechanism),
  F (squeeze + tight invalidation), G (fuzzy rejection). **B wins all five, margins 1–2.**
- D vs C/E/F/G: D's dated CPI beats C; D's crisply stated catalyst + documented $1,500 resistance beats E's vaguer
  mechanism; D beats F (documented resistance vs speculative squeeze) and G (dated event vs fuzzy rejection).
  **D wins all four, margins 1–2.**
- E vs C/F/G: dated CPI beats ETF flip, squeeze, fuzzy rejection. **E wins all three, margins 1–2.**
- C vs F/G: C's verifiable fact (ten straight weeks of ETF outflows, $365M last week) beats F's squeeze and G's
  fuzzy rejection. **C wins both, margin 1.**
- F vs G: dated CPI event beats fuzzy rejection count. **F wins, margin 1.**

## Standings

| Candidate | W–L | Notes |
|---|---|---|
| **A** | **6–0** | Undefeated. Dated CPI + mechanism + round-number invalidation below 24h low. |
| B | 5–1 | Loses only to A (soft print matches pre-release reporting better than hot). |
| D | 4–2 | Loses to A, B (invalidation $1,408 too tight vs spot). |
| E | 3–3 | |
| C | 2–4 | |
| F | 1–5 | |
| G | 0–6 | |

## Winner

**Candidate A** — `ETH rallies to $1,470 tomorrow as a cooler-than-expected November CPI at 8:30 AM ET fuels rate-cut bets, invalidated if ETH falls below $1,400.` (143 chars)

Why it wins: direction + one dated, checkable catalyst (Nov CPI, Thu Dec 10, 8:30 AM ET, BLS) + exact
invalidation $1,400; target +3.5% sits just above the 24h high $1,464 (plausible one-day move after a 15–17%
bounce off $1,247 with RSI ~28); invalidation below the 24h low $1,408 is a genuine structural break, not noise;
no hedge words, one sentence, one catalyst, one direction. No candidate clearly beats it, so no rebuild is needed.
