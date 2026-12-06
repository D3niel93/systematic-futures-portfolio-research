# Provenance and limitations

Published 2026-10-14 from a private personal research workspace. Actual derived research outputs are distinguished from synthetic tests. Historical scripts preserve research lineage; they require the original private cache layout and are not promised to run from this repository alone.

No licensed raw tick/OHLC feed, personal CV, broker account configuration, credentials, vendor SDK, compiled trading binary or trading account history is included. Published ledgers are backtest outputs, not broker statements. Raw data reproduction requires your own legally obtained data.

All quantitative findings are **provisional research** under the validation protocol. Train/validation/test labels describe local experiments. Searches involved many strategies, thresholds and exits; selection bias remains possible. Public tests validate only the explicitly tested functions.

Profit factor = sum positive PnL / absolute sum negative PnL; WR counts net PnL > 0; zero outcomes are not wins. Expectancy is mean net PnL. Closed-trade equity drawdown includes initial zero equity. Costs and assumed fills may differ from real execution. Neither classification accuracy nor historical PF establishes a tradeable or future edge.

Public repositories do not automatically grant an open-source license. No redistribution of third-party data or platform software is authorized.

## Update 2026-12-06: four MNQ sleeves
`data/trades.csv` gained Twin Continuation MNQ, Monday Long MNQ, LINEARSTD2 BO MNQ and LINEARSTD2 4DEV MNQ 1m (conversion in `archive/add_sleeves_2026-12-06.py`; sources are private ledgers of derived backtest outputs). Source code of the third-party Twin and Monday rules is not published. Ledger `time` is the exit time (UTC) except LINEARSTD2 BO, where only the signal minute exists. `planned_risk` is the fixed stop plus costs where the stop is fixed (BO $302, 4DEV $602) and blank where the stop varies (Twin, Monday).
