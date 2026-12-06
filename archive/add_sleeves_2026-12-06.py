"""Appends four MNQ sleeves to data/trades.csv from private backtest ledgers (derived outputs only).
Each sleeve: 1 MNQ per signal (not risk-resized to $500). `time` = exit time in UTC when the source has it,
otherwise the signal minute (LINEARSTD2 BO). Source paths are private; this script documents the conversion.
"""
import pandas as pd
IP = r"C:\Users\Daniel\Desktop\IP-STRATEGY\backtest_python\out"
NQ = r"C:\Users\Daniel\Desktop\BH\TRADING\NQ"
rows = []

def ct_to_utc(s):
    return (pd.to_datetime(s).dt.tz_localize("America/Chicago", ambiguous="NaT", nonexistent="shift_forward")
            .dt.tz_convert("UTC").dt.tz_localize(None))

for name, f, risk in (("Twin Continuation MNQ", "trades_Twin_Continuation.csv", ""), ("Monday Long MNQ", "trades_Monday_Long_NQ.csv", "")):
    d = pd.read_csv(f"{IP}/{f}")
    t = ct_to_utc(d.exit_time)
    rows.append(pd.DataFrame(dict(strategy=name, time=t, pnl=(d.net * 2).round(2), quantity=1, planned_risk=risk,
                                   cost_model="0.65 NQ pts = $1.30 per MNQ round trip embedded in net")))
d = pd.read_csv(f"{NQ}/LINEARSTD2_BO/report/LINEARSTD2_BO_trade.csv")
rows.append(pd.DataFrame(dict(strategy="LINEARSTD2 BO MNQ", time=pd.to_datetime(d.minuto_segnale_utc), pnl=d.netto_usd, quantity=1,
                               planned_risk=302.0, cost_model="$2 per MNQ round trip embedded in net; time = signal minute")))
d = pd.concat([pd.read_csv(f"{NQ}/ROTTURA_4DEV/report/trade.csv"), pd.read_csv(f"{NQ}/ROTTURA_4DEV/report/trade_2026.csv")])
d = d.drop_duplicates("entrata_utc").sort_values("entrata_utc")
rows.append(pd.DataFrame(dict(strategy="LINEARSTD2 4DEV MNQ 1m", time=pd.to_datetime(d.uscita_utc), pnl=d.usd, quantity=1,
                               planned_risk=602.0, cost_model="$2 per MNQ round trip embedded in net")))
new = pd.concat(rows)
old = pd.read_csv("data/trades.csv")
new["time"] = new.time.dt.strftime("%Y-%m-%d %H:%M:%S.000")
out = pd.concat([old[~old.strategy.isin(new.strategy.unique())], new]).sort_values("time", kind="stable")
out.to_csv("data/trades.csv", index=False, quoting=1)
print(new.groupby("strategy").agg(n=("pnl", "size"), net=("pnl", "sum"), a=("time", "min"), b=("time", "max")))
