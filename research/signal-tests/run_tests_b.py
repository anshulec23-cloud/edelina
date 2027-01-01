"""Runs B1-B6 in RULES.md. Usage: python run_tests_b.py DATA_DIR PART   PART: macro | shares | capex  (downloads what is missing)."""
import json, subprocess, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
np.seterr(all="ignore")
D, part = Path(sys.argv[1]), sys.argv[2]; D.mkdir(parents=True, exist_ok=True)
def get(name, url):
    p = D / name
    if not p.exists() or p.stat().st_size < 500:
        subprocess.run(["curl", "-sS", "--http1.1", "-m", "60", "-f", "-A", "research-script/1.0", "-o", str(p), url]); time.sleep(.3)
    return p
fred = lambda s: pd.read_csv(get(s + ".csv", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}"), parse_dates=[0], index_col=0, na_values=".").iloc[:, 0]
month = lambda x: x.resample("MS").mean()

if part == "macro":
    rec = fred("USREC"); sp = month(fred("GS10"))
    sig = {"Yield curve (inverted = alarm)": -(sp - fred("TB3MS")), "Jobless claims, 12-month change": np.log(month(fred("ICSA"))).diff(12), "Building permits, 12-month fall": -np.log(fred("PERMIT")).diff(12),
           "Baa bond spread": fred("BAA") - sp, "Financial conditions (NFCI)": month(fred("NFCI")), "Consumer sentiment, 12-month fall": -fred("UMCSENT").ffill(limit=2).diff(12)}
    fut = pd.concat([rec.shift(-k) for k in range(1, 13)], axis=1).max(axis=1, skipna=False)
    def auc(x, y):
        r = stats.rankdata(x); n1 = y.sum(); n0 = len(y) - n1
        return np.nan if n1 == 0 or n0 == 0 else (r[y == 1].sum() - n1 * (n1 + 1) / 2) / n1 / n0
    def logit(x, y):
        X = np.c_[np.ones(len(x)), x]; b = np.zeros(2)
        for _ in range(25):
            p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30))); H = (X * (p * (1 - p))[:, None]).T @ X + 1e-3 * np.eye(2); s = np.linalg.solve(H, X.T @ (y - p) - 1e-3 * b); b += np.clip(s, -5, 5)
            if abs(s).max() < 1e-6: break
        return b
    rng = np.random.default_rng(0)
    def one(item):
        n, x = item; d = pd.concat([x, fut, rec], axis=1, sort=True).dropna(); d.columns = ["x", "y", "r"]; d = d[d.r == 0]
        x, y = d.x.values, d.y.values; h = len(d) // 2
        blk = (d.index.year // 5).values; u = np.unique(blk); ix = {b: np.flatnonzero(blk == b) for b in u}
        bs = [auc(x[i], y[i]) for i in (np.concatenate([ix[b] for b in rng.choice(u, len(u))]) for _ in range(1000))]
        t0 = d.index[0] + pd.DateOffset(years=15); f = []
        for t in d.index[d.index >= t0]:
            k = d.index.searchsorted(t - pd.DateOffset(months=12), side="right"); m, s = x[:k].mean(), x[:k].std()
            b = logit((x[:k] - m) / s, y[:k]); f.append((1 / (1 + np.exp(-(b[0] + b[1] * (d.x[t] - m) / s))), y[:k].mean(), d.y[t]))
        f = np.array(f); split = d.index[d.index >= t0][len(f) // 2].year; skill = 1 - ((f[:, 0] - f[:, 2]) ** 2).sum() / ((f[:, 1] - f[:, 2]) ** 2).sum()
        k = len(f) // 2; sk = [1 - ((g[:, 0] - g[:, 2]) ** 2).sum() / ((g[:, 1] - g[:, 2]) ** 2).sum() for g in (f[:k], f[k:])]
        lo, hi = np.nanpercentile(bs, [5, 95]); a = auc(x, y), auc(x[:h], y[:h]), auc(x[h:], y[h:])
        return f"{n} | from {d.index[0].year} | {a[0]:.2f} ({lo:.2f}-{hi:.2f}) | {a[1]:.2f} / {a[2]:.2f} | {skill:+.1%} ({sk[0]:+.0%} before {split}, {sk[1]:+.0%} after) | {'Predicts' if lo > .5 and min(a[1:]) > .6 and skill > 0 else 'Does not pass'}"
    print("B1 signal | start | AUC (90% range) | halves | forecast better than past average by (halves) | verdict")
    for i in sig.items(): print(one(i))
    inv = (fred("GS10") - fred("TB3MS")).dropna() < 0; st = rec.index[(rec == 1) & (rec.shift(1) == 0)]
    first = [t for t in inv.index[inv] if not inv[t - pd.DateOffset(months=12):t - pd.DateOffset(months=1)].any()]
    print("Inversions ->", [(str(t.date())[:7], next((f"{round((s-t).days/30.4)} months to recession" for s in st if s >= t and (s - t).days < 24 * 31), "none within 24 months")) for t in first])
    sa = fred("SAHMREALTIME") >= .495
    tr = [t for t in sa.index[sa] if not sa[t - pd.DateOffset(months=12):t - pd.DateOffset(months=1)].any()]
    print("B2 Sahm ->", [(str(t.date())[:7], min(((round((t - s).days / 30.4)) for s in st), key=abs)) for t in tr], "months after nearest start")
    print("Recession starts since 1960:", [str(s.date())[:7] for s in st if s.year >= 1960])

if part == "shares":
    K = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
    def french(z, f, block=0):
        L = zipfile.ZipFile(get(z, K + f)).read(zipfile.ZipFile(D / z).namelist()[0]).decode("latin1").splitlines()
        hd = [i for i, l in enumerate(L) if l.startswith(",")][block]; out = []
        for l in L[hd + 1:]:
            c = l.split(",")
            if not (c[0].strip().isdigit() and len(c[0].strip()) == 6): break
            out.append([c[0].strip()] + [float(v) for v in c[1:]])
        t = pd.DataFrame(out, columns=["d"] + [c.strip() for c in L[hd].split(",")[1:]]).set_index("d"); t.index = pd.to_datetime(t.index, format="%Y%m"); return t.where(t > -99) / 100
    f3, f5 = french("ff3.zip", "F-F_Research_Data_Factors_CSV.zip"), french("ff5.zip", "F-F_Research_Data_5_Factors_2x3_CSV.zip")
    S = {"Small size": (f3["SMB"], 1981), "Cheap price (value)": (f3["HML"], 1992), "Momentum": (french("mom.zip", "F-F_Momentum_Factor_CSV.zip").iloc[:, 0], 1993),
         "High profit": (f5["RMW"], 2013), "Low investment": (f5["CMA"], 2008), "One-month reversal": (french("strev.zip", "F-F_ST_Reversal_Factor_CSV.zip").iloc[:, 0], 1990)}
    print("B3 pattern | paper | before: % a year (t) | after: % a year (t) | verdict")
    for n, (x, y) in S.items():
        a, b = x[x.index.year <= y].dropna(), x[x.index.year > y].dropna(); t = lambda z: stats.ttest_1samp(z, 0).statistic
        print(f"{n} | {y} | {a.mean()*12:+.1%} ({t(a):.1f}) | {b.mean()*12:+.1%} ({t(b):.1f}) | {'Predicts' if t(b) > 2 else 'Does not pass'}")
    I = french("ind49.zip", "49_Industry_Portfolios_CSV.zip"); lr = np.log1p(I)
    m = lr.rolling(11, min_periods=11).sum().shift(2); rk = m.rank(axis=1); n = m.notna().sum(axis=1)
    w = ((rk.gt(n - 10, axis=0)).astype(float) - (rk <= 10).astype(float)) / 10; w = w[n >= 30]; g = (w * I.reindex(w.index)).sum(axis=1); to = w.diff().abs().sum(axis=1).iloc[1:]
    for lab, z in (("to 1999", g[g.index.year <= 1999]), ("2000 on", g[g.index.year > 1999])):
        tt = stats.ttest_1samp(z, 0).statistic; tv = to[z.index.intersection(to.index)].mean(); print(f"B4 industry momentum {lab}: {z.mean()*12:+.1%} a year, t {tt:.1f}, n {len(z)}; cost per trade that wipes it out {z.mean()/tv:.2%}")
    mk = np.log1p(f3["Mkt-RF"] + f3["RF"]).reindex(I.index); c = lr.cumsum(); mc = mk.cumsum(); ev = []; allc = []
    r2, m2 = np.exp(lr.rolling(24).sum()) - 1, np.exp(mk.rolling(24).sum()) - 1
    for ind in I:
        lock = -99; v = c[ind].where(I[ind].notna()).values
        for i in range(24, len(I) - 24):
            if np.isnan(r2[ind].iloc[i]) or np.isnan(v[i:i + 25]).any(): continue
            path = v[i:i + 25]; crash = (path - np.maximum.accumulate(path)).min() <= np.log(.6); rel = np.exp(path[-1] - path[0]) - np.exp(mc.iloc[i + 24] - mc.iloc[i]); rec = (I.index[i], ind, crash, rel); allc.append(rec)
            if r2[ind].iloc[i] > 1 and r2[ind].iloc[i] - m2.iloc[i] > 1 and i > lock: ev.append(rec); lock = i + 24
    for lo, hi in ((1926, 2030), (1926, 1949), (1950, 2030)):
        e, a = ([x for x in z if lo <= x[0].year <= hi] for z in (ev, allc))
        print(f"B5 {lo}-{min(hi, 2024)}: {len(e)} booms; 40% fall {np.mean([x[2] for x in e]):.0%} vs {np.mean([x[2] for x in a]):.0%} normally; 2-year return against market {np.mean([x[3] for x in e]):+.0%} mean, {np.median([x[3] for x in e]):+.0%} median vs {np.median([x[3] for x in a]):+.0%}; separate years {len({x[0].year for x in e})}")
    print("Boom cases since 2015:", [(str(e[0].date())[:7], e[1], "fell 40%" if e[2] else "did not") for e in ev if e[0].year >= 2015])
    hot = r2[(r2 > 1) & (r2.sub(m2, axis=0) > 1)].iloc[-24:].stack(); print("In a boom in the last 24 months:", [(str(a.date())[:7], b, f"{v:+.0%}") for (a, b), v in hot.dropna().items()])
    cur = (r2.iloc[-1] - m2.iloc[-1]).sort_values()[::-1][:5]; print("Now, 2-year return ahead of market to", I.index[-1].date(), {k: f"{v:+.0%}" for k, v in cur.items()})

if part == "capex":
    T = {"cx": ["PaymentsToAcquirePropertyPlantAndEquipment"], "op": ["OperatingIncomeLoss"], "rev": ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet"]}
    Y = range(2010, 2026); J = [(f"fr_{g}_{y}.json", f"https://data.sec.gov/api/xbrl/frames/us-gaap/{g}/USD/CY{y}.json") for v in T.values() for g in v for y in Y if not (g == "SalesRevenueNet" and y > 2018)]
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda a: get(*a), J))
    def load(g, y):
        p = D / f"fr_{g}_{y}.json"
        try: return pd.Series({r["cik"]: r["val"] for r in json.loads(p.read_text())["data"]}, dtype=float)
        except Exception: return pd.Series(dtype=float)
    V = {k: pd.DataFrame({y: pd.concat([load(g, y) for g in v], axis=1).max(axis=1) for y in Y}) for k, v in T.items()}
    ids = V["cx"].index.intersection(V["op"].index).intersection(V["rev"].index); cx, op, rv = (V[k].loc[ids] for k in ("cx", "op", "rev"))
    mar, inten = op / rv, cx / rv; res = []
    for y in range(2011, 2024):
        z = pd.DataFrame({"s": inten[y] - inten[y - 1], "o": mar[y + 2] - mar[y], "m": mar[y], "g": np.log(rv[y] / rv[y - 1])})[(rv[y] >= 5e8) & (rv[y - 1] > 1e8) & (rv[y + 2] > 1e8)].replace([np.inf, -np.inf], np.nan).dropna()
        R = z.rank(); X = np.c_[np.ones(len(R)), R.m, R.g]; e = [v - X @ np.linalg.lstsq(X, v, rcond=None)[0] for v in (R.s.values, R.o.values)]
        q = pd.qcut(z.s.rank(), 5, labels=False); res.append((y, len(z), np.corrcoef(*e)[0, 1], z.o[q == 4].median(), z.o[q == 0].median()))
    r = pd.DataFrame(res, columns=["year", "firms", "corr", "top_fifth", "bottom_fifth"]); k = len(r) // 2
    print(r.round(3).to_string(index=False)); c = r["corr"]; p = stats.ttest_1samp(c, 0).pvalue
    print(f"B6 mean correlation {c.mean():+.3f}, p {p:.4f}, halves {c[:k].mean():+.3f}/{c[k:].mean():+.3f}; median margin change after biggest jump {r.top_fifth.mean():+.2%}, smallest {r.bottom_fifth.mean():+.2%}")
