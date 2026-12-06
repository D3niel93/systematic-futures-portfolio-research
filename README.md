# Systematic futures research portfolio

Recruiter-facing index and reproducible portfolio analytics for a personal systematic futures research program.

## Explore the projects
The [complete Word research report](reports/research_report/Systematic_Futures_Research_Report_DRAFT.docx) covers all six strategy modules in 34 sections, with 20 tables and 11 figures. It is written in Italian. Structural and numerical checks passed; Word pagination has not been visually verified, so the document remains a draft. See [report evidence and reproducibility](docs/full_report.md).

- [Volatility prediction and confidence/coverage](https://github.com/D3niel93/intraday-volatility-regime-research)
- [Causal adaptive exit selection](https://github.com/D3niel93/adaptive-futures-exit-research)
- [Event ordering and backtest validation](https://github.com/D3niel93/event-driven-backtesting-lab)
- [Native C# signal and demo execution architecture](https://github.com/D3niel93/quantower-strategy-engine)

## Portfolio scope
| Strategy | Research market | Role |
|---|---|---|
| CVD reversal | M6E | Order-flow reversal |
| Adaptive impulse | MNQ | Momentum continuation |
| CAD PDL/PDH fade | MCD (micro CAD) | Prior-day levels |
| VXN reversal, 5m walk-forward | MNQ | Forecast-band mean reversion |
| Vault break | MNQ | Breakout |
| Overnight bias ORB | MNQ | Overnight-conditioned opening breakout |
| Twin Continuation | MNQ | Swing breakout + morning momentum (third-party rules, 1m) |
| Monday Long | MNQ | Calendar long, only used alongside other sleeves (third-party rules, 5m) |
| LINEARSTD2 BO | MNQ | Regression-channel 2-sigma breakout, ATR-calm filter (15m channel, 1m signal) |
| LINEARSTD2 4DEV | MNQ | Regression-channel 4-sigma breakout, ATR-expansion filter (1m) |

**MCD means micro CAD, not McDonald's.** The Quantower demo port uses standard 6C with different tick value/contract sizing; research dollars must not be copied across instruments. M6E fade and VWAP pullback variants were removed. Vault and Overnight are independent interpretations of an externally discussed strategy: [source video](https://www.youtube.com/watch?v=A0G14JYYVTk). No ownership of that underlying idea is claimed.

## Reproduce the published ledger analysis
```bash
python -m pip install -r requirements.txt
python report.py
python -m unittest discover -s tests -v
```
The published ledger is filtered to exclude VWAP pullback. The script rebuilds aggregate and per-strategy WR, PF, expectancy, daily Sharpe, trade-equity DD, monthly PnL and daily correlations, with plots. Dates and all metrics come from the actual ledger, not a manually written CV table. PnL is USD, with modeled costs already embedded: $1 round trip per contract. Do not subtract the same cost twice.

## Risk and interpretation
Reference capital $50,000; fixed maximum planned setup risk $500 (1% reference capital), not compounding. Multi-level same-setup legs split the budget. Whole contracts and actual stop gaps can prevent exact 1% sizing. Realized/closed-trade DD is not intratrade mark-to-market DD. Sharpe uses observed business-day PnL with zero-filled weekdays and sqrt(252), distinct from older sqrt(365) calendar reports.

Historical strategies were combined as independent sleeves. The native adapter gates concurrent entries on the same account/instrument, so the historical aggregate is **not** a demo/live execution forecast. Correlation is sample-dependent and low correlation does not establish independence. Available 2026 is partial; no live audited record or guaranteed return is claimed.

## Evidence, not performance promises
![Historical closed-trade equity](reports/equity.png)

The original six sleeves have 1,549 rows, net modeled PnL $62,213, PF 1.373, WR 71.01%, mean $40.16/row and closed-trade DD $5,007 over 2025-01-02–2026-09-02, with unequal sleeve coverage.

**Added 2026-12-06: four MNQ sleeves** (Twin Continuation 280 trades, Monday Long 46, LINEARSTD2 BO 370, LINEARSTD2 4DEV 305; see [`reports/summary.csv`](reports/summary.csv)). They differ from the first six: 1 MNQ per signal (not resized to $500 planned risk), longer and different periods (from 2023-08 for the two LINEARSTD2 sleeves, 2024-09 for Twin, 2024-10 for Monday), costs $1.30-$2 per round trip, and `time` is the exit time (LINEARSTD2 BO: signal minute). The `TOTAL` row now mixes all ten sleeves and is **not comparable** with the figure above or with any one-account simulation. Twin Continuation and Monday Long implement rules supplied by a third party (parameter origin unknown, so the selection period is not known); the LINEARSTD2 sleeves are own research with rules frozen on 2026-11-14 (BO) and 2026-12-04 (4DEV). LINEARSTD2 4DEV in 2026: 75 trades, t = 1.33. These are provisional research outputs, not a live track record. Inspect [recomputed summary](reports/summary.csv), [year split](reports/by_year.csv), [monthly output](reports/monthly.csv), [correlations](reports/daily_correlation.csv) and [recruiter notes](docs/recruiter_notes.md).

See [data provenance and limitations](docs/provenance.md). Results are backtests, not audited live returns. The public runnable commands reproduce derived-output analytics or synthetic checks, not the entire licensed-data research process.
