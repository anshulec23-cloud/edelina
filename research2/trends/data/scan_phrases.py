"""S2: rising phrases in article titles, 2023 v 2026. Usage: python3 scan_phrases.py CACHE_DIR"""
import json, re, sys, time, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
C = Path(sys.argv[1]); C.mkdir(parents=True, exist_ok=True)
def page(a):
    y, seed, p = a; f = C / f"s_{y}_{seed}_{p}.json"
    u = f"https://api.openalex.org/works?filter=publication_year:{y},type:article,language:en&sample=10000&seed={seed}&per-page=200&page={p}&select=id,title"
    if not f.exists():
        for i in range(3):
            try: f.write_bytes(urllib.request.urlopen(u, timeout=60).read()); break
            except Exception as e: print("retry", e); time.sleep(3)
    return y, [(w["id"], w["title"]) for w in json.loads(f.read_text())["results"] if w["title"]]
T = {2023: {}, 2026: {}}
with ThreadPoolExecutor(6) as ex:
    for y, r in ex.map(page, [(y, s, p) for y in T for s in range(1, 5) for p in range(1, 51)]): T[y].update(r)
stop = set("the a an of and in on for to with by from at as is are using via based its their into between under through among during or be how what can it new study analysis approach review case effect effects role".split())
def grams(t):
    w = re.findall(r"[a-z][a-z0-9\-]+", re.sub(r"<[^>]+>", " ", t.lower())); out = set()
    for n in (2, 3):
        for i in range(len(w) - n + 1):
            g = w[i:i + n]
            if g[0] not in stop and g[-1] not in stop: out.add(" ".join(g))
    return out
K = {y: Counter(g for t in set(d.values()) for g in grams(t)) for y, d in T.items()}
n = {y: len(set(d.values())) for y, d in T.items()}; print("titles", n)
rows = []
for g, b in K[2026].items():
    a = K[2023][g]
    if b >= 8:
        lo = np.log((b + 1) / n[2026]) - np.log((a + 1) / n[2023]); rows.append((lo / np.sqrt(1 / (b + 1) + 1 / (a + 1)), g, a, b))
rows.sort(reverse=True)
for z, g, a, b in rows[:220]: print(f"{z:5.1f} {a:4d} {b:4d}  {g}")
