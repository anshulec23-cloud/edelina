"""Runs tests T1-T12 in RULES.md. Usage: python run_tests.py DATA_DIR  (downloads files that are missing)."""
import json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True)
WB = "https://api.worldbank.org/v2/country/{}?format=json&per_page=20000"
URLS = {
    "shiller.csv": "https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv",
    "pink.xlsx": "https://thedocs.worldbank.org/en/doc/18675f1d1639c7a34d463f59263ba0a2-0050012025/related/CMO-Historical-Data-Monthly.xlsx",
    "wb_countries.json": "https://api.worldbank.org/v2/country?format=json&per_page=400",
    "wb_gdp.json": WB.format("all/indicator/NY.GDP.PCAP.KD.ZG"),
    "wb_inv.json": WB.format("all/indicator/NE.GDI.FTOT.ZS"),
    "wb_credit.json": WB.format("all/indicator/FS.AST.PRVT.GD.ZS"),
    "wb_fdi.json": WB.format("all/indicator/BX.KLT.DINV.WD.GD.ZS"),
}
def fetch(name, url):
    p = D / name
    if not p.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "research-script"})
        p.write_bytes(urllib.request.urlopen(req, timeout=120).read()); time.sleep(.3)
    return p
with ThreadPoolExecutor(4) as ex_: list(ex_.map(lambda a: fetch(*a), URLS.items()))
rows = []
def out(t, name, result, n, p=None, h1=None, h2=None, verdict=""):
    rows.append(dict(test=t, signal=name, result=result, n=n, p=None if p is None else round(p, 4), first_half=h1, second_half=h2, verdict=verdict))

# ---------- US market
s = pd.read_csv(D / "shiller.csv", parse_dates=["Date"]).set_index("Date").astype(float)
P, Dv, CPI, Y = s["SP500"], s["Dividend"].replace(0, np.nan).ffill(), s["Consumer Price Index"], s["Long Interest Rate"]
E = s["Earnings"].replace(0, np.nan)
tr = (P + Dv / 12) / P.shift(1)                       # monthly nominal total return factor
real = np.log(tr * CPI.shift(1) / CPI).fillna(0).cumsum()
def oos(x, h, start="1927-01-01"):
    y = (real.shift(-h) - real) / (h / 12)
    df = pd.DataFrame({"x": x, "y": y}); pred = []
    full = df.dropna(); cs = full.assign(xx=full.x**2, xy=full.x * full.y, n=1.0).cumsum()     # running sums, so each refit is instant
    for t in full.index[full.index >= start]:
        i = full.index.searchsorted(t - pd.DateOffset(months=h), side="right") - 1
        if i < 119: continue
        c = cs.iloc[i]; b = (c.n * c.xy - c.x * c.y) / (c.n * c.xx - c.x**2); a = (c.y - b * c.x) / c.n
        pred.append((t, a + b * full.at[t, "x"], c.y / c.n, full.at[t, "y"]))
    q = pd.DataFrame(pred, columns=["t", "m", "avg", "y"]).set_index("t")
    r2 = lambda z: 1 - ((z.y - z.m) ** 2).sum() / ((z.y - z.avg) ** 2).sum()
    d = (q.y - q.avg) ** 2 - ((q.y - q.m) ** 2 - (q.avg - q.m) ** 2)      # Clark-West
    import statsmodels.api as sm
    cw = sm.OLS(d, np.ones(len(d))).fit(cov_type="HAC", cov_kwds={"maxlags": h})
    p = 1 - stats.norm.cdf(cw.tvalues.iloc[0]); k = len(q) // 2
    a, b = r2(q.iloc[:k]), r2(q.iloc[k:])
    ok = p < .05 and a > 0 and b > 0
    return r2(q), len(q), p, a, b, ("Predicts" + (" (strong)" if p < .004 else "")) if ok else "Does not pass", q
cape = np.log(s["PE10"].replace(0, np.nan))
fed = (E.shift(3) / P - Y / 100)                      # earnings known with a 3-month delay
for t, n, x, h in [("T1", "CAPE -> next 1 year", cape, 12), ("T2", "CAPE -> next 10 years", cape, 120), ("T3", "Earnings yield minus bond yield -> next 1 year", fed, 12)]:
    r, k, p, a, b, v, q = oos(x, h)
    out(t, n, f"out-of-sample R2 {r:+.1%}", k, p, f"{a:+.1%}", f"{b:+.1%}", v)
    if t == "T2": print("T2 mean absolute error, points a year: CAPE", round((q.y-q.m).abs().mean()*100,2), "average", round((q.y-q.avg).abs().mean()*100,2), "; last finished start", q.index[-1].date())
sig = (P > P.rolling(10).mean()).shift(2)              # signal from month t-2, held in month t
ex = (tr - 1 - Y.shift(1) / 1200)[s.index >= "1927-01-01"]
strat = ex.where(sig[ex.index] == True, 0)
ok = ex.notna(); ex, strat = ex[ok], strat[ok]
sh = lambda z: z.mean() / z.std() * 12 ** .5
k = len(ex) // 2; d = strat / strat.std() - ex / ex.std()
tt = stats.ttest_1samp(d, 0)
out("T4", "Price above 10-month average", f"Sharpe {sh(strat):.2f} vs always holding {sh(ex):.2f}; return {strat.mean()*12:.1%} vs {ex.mean()*12:.1%} a year above bonds", len(ex), tt.pvalue,
    f"{sh(strat[:k]):.2f} vs {sh(ex[:k]):.2f}", f"{sh(strat[k:]):.2f} vs {sh(ex[k:]):.2f}", "Predicts" if tt.pvalue < .05 and sh(strat[:k]) > sh(ex[:k]) and sh(strat[k:]) > sh(ex[k:]) else "Does not pass")

# ---------- rank tests
def ranktest(t, name, pairs):
    """pairs: list of (label, signal Series, outcome Series)"""
    c, gap = [], []
    for lab, x, y in pairs:
        z = pd.concat([x, y], axis=1).replace([np.inf, -np.inf], np.nan).dropna(); z.columns = ["x", "y"]
        if len(z) < 15: continue
        c.append(stats.spearmanr(z.x, z.y)[0]); q = max(len(z) // 5, 1); o = z.sort_values("x").y
        gap.append(o.iloc[-q:].mean() - o.iloc[:q].mean())
    c = np.array(c); p = stats.ttest_1samp(c, 0).pvalue; k = len(c) // 2; a, b = c[:k].mean(), c[k:].mean()
    ok = p < .05 and a * b > 0
    out(t, name, f"mean rank correlation {c.mean():+.2f}; top fifth minus bottom fifth {np.mean(gap):+.1%}", len(c), p, f"{a:+.2f}", f"{b:+.2f}", ("Predicts" + (" (strong)" if p < .004 else "")) if ok else "Does not pass")

raw = pd.read_excel(D / "pink.xlsx", sheet_name="Monthly Prices", header=None)
hdr = next(i for i in range(12) if raw.iloc[i].astype(str).str.contains("Crude oil, average").any())
first = next(i for i in range(hdr, hdr + 8) if str(raw.iat[i, 0]).startswith("1960M01"))
C = raw.iloc[first:].copy(); C.index = pd.to_datetime(C[0].astype(str), format="%YM%m"); C = C.iloc[:, 1:]; C.columns = raw.iloc[hdr, 1:].astype(str).str.strip()
C = C.apply(pd.to_numeric, errors="coerce")
drop = [c for c in C if c in ("Crude oil, average", "Natural gas index", "Tea, avg 3 auctions")]   # averages of other columns
lc = np.log(C.drop(columns=drop)); print("commodities", lc.shape, lc.index[-1].date())
at = lambda y: lc.loc[f"{y}-01-01"]
last = lc.index[-1].year
ranktest("T5", "Commodity 12-month rise -> next 12 months", [(y, at(y) - at(y - 1), at(y + 1) - at(y)) for y in range(1961, last) if f"{y+1}-01-01" in lc.index])
ranktest("T6", "Commodity 36-month rise -> next 36 months", [(y, at(y) - at(y - 3), at(y + 3) - at(y)) for y in range(1963, last - 2, 3) if f"{y+3}-01-01" in lc.index])

def wb(n):
    j = json.loads((D / n).read_text())[1]
    return pd.DataFrame([(r["countryiso3code"], int(r["date"]), r["value"]) for r in j], columns=["c", "y", "v"]).pivot_table(index="c", columns="y", values="v")
cty = {r["id"] for r in json.loads((D / "wb_countries.json").read_text())[1] if r["region"]["value"] != "Aggregates"}
Gall = wb("wb_gdp.json"); G = Gall[Gall.index.isin(cty)] / 100
oil = C["Crude oil, average"].resample("YE").mean(); oil.index = oil.index.year; rise = oil.pct_change()
w = Gall.loc["WLD"]; nxt = w.shift(-1).dropna(); ev = [y for y in rise.index if rise[y] > .5 and y in nxt.index]
base = nxt[[y for y in nxt.index if y not in ev and y >= 1961]]
out("T7", "Oil up over 50% in a year -> world growth per person next year", f"{nxt[ev].mean():.2f}% after {len(ev)} events {ev} vs {base.mean():.2f}% in other years", len(ev), None, verdict="Too few events to judge")
avg = lambda a, b: G[[y for y in range(a, b + 1) if y in G]].mean(axis=1, skipna=False)
Cr, Iv, F = (wb(n)[lambda d: d.index.isin(cty)] for n in ("wb_credit.json", "wb_inv.json", "wb_fdi.json"))
ylast = int(G.columns[G.notna().sum() > 100].max()); print("last growth year", ylast)
rng = [y for y in range(1973, ylast - 2, 3)]
ranktest("T8", "Rise in private credit share -> growth next 3 years", [(y, Cr[y] - Cr[y - 3], avg(y + 1, y + 3)) for y in rng if y in Cr and y - 3 in Cr])
ranktest("T9", "Rise in investment share -> growth next 3 years", [(y, Iv[y] - Iv[y - 3], avg(y + 1, y + 3)) for y in rng if y in Iv and y - 3 in Iv])
ranktest("T10", "Foreign investment share -> growth next 3 years", [(y, F[[y - 2, y - 1, y]].mean(axis=1), avg(y + 1, y + 3)) for y in rng if y - 2 in F])
ranktest("T11", "Past 5-year growth -> next 5 years", [(y, avg(y - 4, y), avg(y + 1, y + 5)) for y in range(1965, ylast - 4, 5)])

oa = {}
for y in (2004, 2008, 2012, 2016, 2020, 2024):
    sr = {}; 
    for fld in range(11, 37):                          # the 26 OpenAlex fields, so each list stays under 200 groups
        u = f"https://api.openalex.org/works?filter=publication_year:{y},type:article,primary_topic.field.id:{fld}&group_by=primary_topic.subfield.id"
        for g in json.loads(fetch(f"oa_{y}_{fld}.json", u).read_text())["group_by"]: sr[g["key_display_name"]] = g["count"]
    oa[y] = pd.Series(sr)
O = pd.DataFrame(oa); O = np.log(O[O.min(axis=1) >= 100]); print("subfields", len(O))
ranktest("T12", "Growth in papers over 4 years -> next 4 years", [(y, O[y] - O[y - 4], O[y + 4] - O[y]) for y in (2008, 2012, 2016, 2020)])
r = pd.DataFrame(rows); r.to_csv(Path(__file__).parent / "results.csv", index=False)
pd.set_option("display.width", 250, "display.max_colwidth", 130); print(r.to_string())
