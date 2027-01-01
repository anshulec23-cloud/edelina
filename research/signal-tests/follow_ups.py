"""Harder checks F1-F5 (RULES.md, Changes). Usage: python follow_ups.py DATA_DIR PART   PART: commodities | countries | papers"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
D, part = Path(sys.argv[1]), sys.argv[2]
def test(name, pairs, control=False):
    c, gap = [], []
    for z in pairs:
        z = pd.concat(z, axis=1).replace([np.inf, -np.inf], np.nan).dropna()
        if len(z) < 15: continue
        r = z.rank(); x, y = r.iloc[:, 0], r.iloc[:, 1]
        if control:
            k = r.iloc[:, 2]; x, y = (v - np.polyval(np.polyfit(k, v, 1), k) for v in (x, y))
        c.append(np.corrcoef(x, y)[0, 1]); q = max(len(z) // 5, 1); o = z.sort_values(z.columns[0]).iloc[:, 1]
        gap.append(o.iloc[-q:].mean() - o.iloc[:q].mean())
    c = np.array(c); k = len(c) // 2
    print(f"{name} | {c.mean():+.2f} | {np.mean(gap):+.1%} | {len(c)} | {stats.ttest_1samp(c,0).pvalue:.4f} | {c[:k].mean():+.2f} | {c[k:].mean():+.2f}")
if part == "commodities":
    raw = pd.read_excel(D / "pink.xlsx", sheet_name="Monthly Prices", header=None)
    h = next(i for i in range(12) if raw.iloc[i].astype(str).str.contains("Crude oil, average").any())
    f = next(i for i in range(h, h + 8) if str(raw.iat[i, 0]).startswith("1960M01"))
    C = raw.iloc[f:].copy(); C.index = pd.to_datetime(C[0].astype(str), format="%YM%m"); C = C.iloc[:, 1:]; C.columns = raw.iloc[h, 1:].astype(str).str.strip()
    L = np.log(C.apply(pd.to_numeric, errors="coerce").drop(columns=["Crude oil, average", "Natural gas index", "Tea, avg 3 auctions"]))
    a = lambda y, m=1: L.loc[f"{y}-{m:02d}-01"]
    test("F1 12-month rise, one-month gap", [(a(y) - a(y - 1), a(y + 1, 2) - a(y, 2)) for y in range(1961, 2025)])
    test("F1 36-month rise, one-month gap", [(a(y) - a(y - 3), a(y + 3, 2) - a(y, 2)) for y in range(1963, 2023, 3)])
if part == "countries":
    cty = {r["id"] for r in json.loads((D / "wb_countries.json").read_text())[1] if r["region"]["value"] != "Aggregates"}
    def wb(n):
        t = pd.DataFrame([(r["countryiso3code"], int(r["date"]), r["value"]) for r in json.loads((D / n).read_text())[1]], columns=["c", "y", "v"]).pivot_table(index="c", columns="y", values="v")
        return t[t.index.isin(cty)]
    G, Iv, F = wb("wb_gdp.json") / 100, wb("wb_inv.json"), wb("wb_fdi.json")
    avg = lambda a, b: G[list(range(a, b + 1))].mean(axis=1, skipna=False)
    R = range(1973, 2023, 3); fd = lambda y: F[[y - 2, y - 1, y]].mean(axis=1)
    test("F2 investment rise, past growth removed", [(Iv[y] - Iv[y - 3], avg(y + 1, y + 3), avg(y - 2, y)) for y in R], True)
    test("F2 foreign investment, past growth removed", [(fd(y), avg(y + 1, y + 3), avg(y - 2, y)) for y in R], True)
    test("F3 foreign investment, no financial centres", [(fd(y).where(fd(y) <= 15), avg(y + 1, y + 3), avg(y - 2, y)) for y in R], True)
    test("F5 growth persistence, windows from 1995", [(avg(y - 4, y), avg(y + 1, y + 5)) for y in range(1995, 2021, 5)])
if part == "papers":
    O = pd.DataFrame({y: pd.Series({g["key_display_name"]: g["count"] for k in range(11, 37) for g in json.loads((D / f"oa_{y}_{k}.json").read_text())["group_by"]}) for y in (2004, 2008, 2012, 2016, 2020, 2024)})
    O = np.log(O[O.min(axis=1) >= 100])
    test("F4 paper growth, 4-year gap", [(O[y] - O[y - 4], O[y + 8] - O[y + 4]) for y in (2008, 2012, 2016)])
    for y in (2012, 2016, 2020):
        g1, g2 = O[y] - O[y - 4], O[y + 4] - O[y]; top = g1.nlargest(len(O) // 5).index
        print(y, f"share of hottest fifth still in hottest fifth: {g2.rank(pct=True)[top].gt(.8).mean():.0%} (20% by luck)")
    g = (O[2024] - O[2020]).sort_values(); print("fastest 2020-24:", ", ".join(f"{k} {np.exp(v)-1:+.0%}" for k, v in g[::-1][:12].items())); print("median", f"{np.exp(g.median())-1:+.0%}")
