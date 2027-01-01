"""S1 and R1-R3: OpenAlex topics. Usage: python3 scan_topics.py CACHE_DIR [core]  (core = vetted journals only)"""
import json, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import rankdata, spearmanr
C = Path(sys.argv[1]); C.mkdir(parents=True, exist_ok=True); H = Path(__file__).parent
CORE = "core" in sys.argv; F, TAG = (",primary_location.source.is_core:true", "core") if CORE else ("", "c")
def get(name, url):
    p = C / name
    if not p.exists():
        for i in range(5):
            try: p.write_bytes(urllib.request.urlopen(url, timeout=90).read()); break
            except Exception as e: print("retry", e, file=sys.stderr); time.sleep(10 * 2 ** i)
    return json.loads(p.read_text())
B = "https://api.openalex.org/"
meta = {}
for p in range(1, 25):
    for t in get(f"topics_{p}.json", f"{B}topics?per-page=200&page={p}")["results"]:
        meta[t["id"].split("/")[-1]] = (t["display_name"], t["subfield"]["display_name"], t["field"]["display_name"])
IDS = sorted(meta); YEARS = range(2012, 2027)
def part(yi):                        # 100 topics a call, because paging through groups needs a key tied to an e-mail address
    y, i = yi
    u = f"{B}works?filter=publication_year:{y},type:article{F},primary_topic.id:{'|'.join(IDS[i:i+100])}&group_by=primary_topic.id&per-page=200"
    return y, {g["key"].split("/")[-1]: g["count"] for g in get(f"{TAG}_{y}_{i}.json", u)["group_by"]}
ALL = {y: {} for y in YEARS}
with ThreadPoolExecutor(1) as ex:
    for y, d in ex.map(part, [(y, i) for y in YEARS for i in range(0, len(IDS), 100)]): ALL[y].update(d)
N = pd.DataFrame({y: pd.Series(d) for y, d in ALL.items()}).fillna(0)
N = N[N.index.isin(meta)]; print("topics", len(N)); print("articles per year", N.sum().astype(int).to_dict())
S = N / N.sum(); L = np.log(S.replace(0, np.nan))
# S1
T = pd.DataFrame(meta, index=["topic", "subfield", "field"]).T.join(N.astype(int))
T["g23_25"] = np.exp(L[2025] - L[2023]) - 1; T["g24_26"] = np.exp(L[2026] - L[2024]) - 1
T.sort_values("g23_25", ascending=False).to_csv(H / ("topics_core.csv" if CORE else "topics_all.csv"), index_label="id", float_format="%.3f")
top = T[(T[2023] >= 300) & (T.g23_25 > 0) & (T.g24_26 > 0)].copy()
top["both"] = top.g23_25.rank(pct=True) + top.g24_26.rank(pct=True)
pd.set_option("display.width", 220, "display.max_colwidth", 70, "display.max_rows", 200)
print(top.sort_values("both", ascending=False).head(70)[["topic", "field", 2023, 2024, 2025, 2026, "g23_25", "g24_26"]].round(2).to_string())
# R1, R3
def resid(a, b): a, b = rankdata(a), rankdata(b); return a - np.polyval(np.polyfit(b, a, 1), b)
print("\nR1/R3: signal t-2->t, outcome t+1->t+3")
r1, r3 = [], []
for t in range(2014, 2023):
    ok = N[[t - 2, t - 1, t, t + 1, t + 3]].min(axis=1) >= 100
    g, o, a = L[t] - L[t - 2], L[t + 3] - L[t + 1], (L[t] - L[t - 1]) - (L[t - 1] - L[t - 2])
    g, o, a = g[ok], o[ok], a[ok]; r1.append(spearmanr(g, o)[0]); r3.append(spearmanr(resid(a, g), resid(o, g))[0])
    q = g >= g.quantile(.95); stay = (o[q] >= o.quantile(.8)).mean()
    print(t, "n", ok.sum(), "R1 %.3f" % r1[-1], "R3 %.3f" % r3[-1], "top 5%% -> top fifth %.2f (luck 0.20)" % stay)
print("mean R1 %.3f  R3 %.3f" % (np.mean(r1), np.mean(r3)))
print("\nR2: breakout among topics of 100-1,000 articles in t-2")
hb = nb = ha = na = 0
for t in range(2014, 2023):
    small = N[t - 2].between(100, 1000); g, o = S[t] / S[t - 2], S[t + 3] / S[t]
    b = small & (g >= 1.5); x, y = (o[b] >= 1.25).sum(), (o[small] >= 1.25).sum(); hb += x; nb += b.sum(); ha += y; na += small.sum()
    print(t, f"breakouts {b.sum()}, grew another 25%: {x} ({x/max(b.sum(),1):.0%}); all small {y/small.sum():.0%}; breakout share later lower than at t: {(o[b]<1).mean():.0%}")
print(f"pooled: breakouts {hb}/{nb} = {hb/nb:.0%}; all small {ha}/{na} = {ha/na:.0%}")
