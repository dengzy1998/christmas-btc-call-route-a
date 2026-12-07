# Candidates — Route A derivation (capitulation-bounce arithmetic)

## Live price evidence (all fetched fresh, Dec 7 2026)

Source: CoinGecko public API, fetched 2026-12-07 08:11 UTC (16:11 CST).
- `GET /api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=7&interval=hourly`
- `GET /api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=30&interval=daily`
- `GET /api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=90&interval=daily`
- `GET /api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true`

Key readings:
- Current price at fetch: **$48,081**, +9.57% in 24h.
- Capitulation low: **$41,334**, Dec 5 13:00 UTC (hourly series minimum).
  (Daily closes: Dec 5 $45,365, Dec 6 $43,042; a second source, CoinMarketCap via
  blockchainreporter.net, put the Dec 5 intraday low near $40,864 — same ~$41k zone.)
- Leg high: **$75,776**, Nov 8 daily (90-day series; Nov 6 $75,781 per other sources —
  consistent ~$75.8k).
- Intermediate high: **$61,243**, Dec 1 11:00 UTC (7-day max); Dec 1 close $59,622.
- Consolidation shelf: daily closes **$58,818–$61,228**, Nov 22–Dec 3 (e.g. Nov 21 $58,818,
  Nov 22 $60,121, Nov 23 $61,172, Nov 24 $61,228, Dec 2 $59,633).
- Bounce: $41,334 -> $48,081 = **+16.3% in ~2 days**. Dec 6 +7.9%, best day since Feb 6.

Corroborating flow data (web search, Dec 7 2026):
- US spot BTC ETFs: record **$6.2bn net outflows in November** (Farside, largest monthly
  on record); **$1.38bn out in December's first four sessions** (Dec 3 -$715.6m, Dec 4
  -$535.7m; one inflow day, Dec 2 +$190.2m).
- Exchange inflows: **~133,000 BTC (~$6.9bn) in one day**, most since the FTX collapse
  (CryptoQuant via Cointelegraph); **$4bn realized losses** on Dec 4, a daily record
  (Glassnode).
- Dec 6 liquidations: ~$465m total, **$283m shorts** (CoinMarketCap).
- Next macro event: **Fed rate decision, Wednesday Dec 9, 2:00 pm ET**.

## The arithmetic (Route A)

- Drop: $75,776 − $41,334 = **$34,442**
- 50% retracement: $41,334 + 0.50 × $34,442 = $41,334 + $17,221 = **$58,555**
- Headline call (rounded): **$58,500**
- Range: **$55,000–$61,000**
  - Lower: 38.2% retracement = $41,334 + 0.382 × $34,442 = $54,491 ≈ $55,000.
  - Upper: Dec 1 high $61,243 ≈ $61,000.
- Confidence: **55%** (a measured bounce to a known shelf, not a trend call; ETF flows
  are still net negative, so the retracement is the claim, not a new high).

## Confluence (second independent level)

The 50% retracement ($58,555) lands **inside the $58.8k–$59.6k shelf** where BTC
consolidated for ~12 days (Nov 22–Dec 3 daily closes $58,818–$61,228). Two independent
constructions — Fibonacci retracement of the Nov 8 → Dec 5 leg, and the prior
support/resistance shelf — point at the same zone. That is the confluence, not a
news-conditional upper bound.

## Alternatives considered

- 38.2% of the big leg ($54,491): too close to the current $48k bounce path to be a
  distinctive Christmas call; used as the range floor instead.
- 61.8% of the big leg ($62,619): above the Dec 1 high and above the shelf; needs ETF
  flows to flip hard positive, which has not happened (only 1 inflow day in the last
  ~2 weeks). Rejected as headline.
- 50% of the short Dec 1 → Dec 5 leg ($61,243 → $41,334, drop $19,909): $51,289 —
  already nearly reached by the current bounce ($48,081 and rising); not a
  Christmas-distance target.
- 200-week MA / realized price: not used — no live verified figure was fetched in this
  session, and the shelf already supplies the second level. (Not invented.)
- Holding the Dec 5 low as the call (bearish): rejected — the +16% two-day bounce,
  record realized-loss flush, and short-liquidation flip argue the washout is spent.

## Invalidation (stated in the entry)

- Daily close under $43,000 (Dec 6 low zone) — bounce fails.
- New low below $41,334 — capitulation was not the low.
- ETF outflows above $500m/day after the Dec 9 Fed decision — flow regime unchanged.
