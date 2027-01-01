"""S3 and R4: Indeed job adverts. Usage: python3 scan_jobs.py REPO_DIR"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr
R = Path(sys.argv[1]); H = Path(__file__).parent; rows = []; W = {}
for f in sorted(R.glob("*/job_postings_by_sector_*.csv")):
    d = pd.read_csv(f, parse_dates=["date"]); d = d[d.variable == "total postings"]; c = f.parent.name
    W[c] = d.pivot_table(index="date", columns="display_name", values="indeed_job_postings_index")
X = {}
for c, w in W.items():
    m = w.rolling(28).mean(); end = m.index[-1]
    r = np.log(m); rel = r.sub(r.median(axis=1), axis=0)     # relative to the country's middle sector
    yo = np.exp(r.loc[end] - r.loc[end - pd.DateOffset(years=1)]) - 1; X[c] = yo - yo.median()
    dates = [end - pd.DateOffset(years=k) for k in range(0, 6)]
    for k in range(len(dates) - 2):
        a, b, s = dates[k], dates[k + 1], dates[k + 2]
        if s < m.index[28]: continue
        g, o = (rel.loc[b] - rel.loc[s]), (rel.loc[a] - rel.loc[b]); ok = g.notna() & o.notna()
        rows.append((c, b.date(), ok.sum(), spearmanr(g[ok], o[ok])[0]))
T = pd.DataFrame(X).T.round(3); T.T.to_csv(H / "jobs_by_sector.csv", index_label="sector")
n = T.notna().sum(); m = T.median()[n >= 4].sort_values()
print("end dates", {c: str(w.index[-1].date()) for c, w in W.items()})
print("12-month advert growth minus the country's middle sector, median over countries (sectors in 4+ countries)")
o = pd.DataFrame({"median": m, "countries": n[m.index], "share_up": (T[m.index] > 0).sum() / n[m.index]})
print(o.tail(15)[::-1].round(2).to_string()); print(o.head(12).round(2).to_string())
q = pd.DataFrame(rows, columns=["country", "signal_end", "sectors", "rho"]); print(q.round(2).to_string())
print("R4 mean rho %.3f, share positive %.2f, n %d" % (q.rho.mean(), (q.rho > 0).mean(), len(q)))
