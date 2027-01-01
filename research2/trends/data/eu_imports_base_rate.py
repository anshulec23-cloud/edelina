"""After a country's share of EU outside imports of a consumer product jumps 3 points in a year, does it rise again? Source: Eurostat DS-045409, full years 2010-2025.
Limits: market above EUR 200m, share at least 10% after the jump and under 35% before. Takes about 2 minutes."""
import json, time, urllib.parse, urllib.request
U = "https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409?"
YEARS = [str(y) for y in range(2010, 2026)]
CODES = "0901 0902 1704 1806 1905 2009 2101 2103 2105 2106 2202 2203 2204 2208 2309 3301 3303 3304 3305 3306 3307 3401 3402 3406 4202 4203 4205 5701 5702 5703 6101 6102 6103 6104 6105 6106 6107 6108 6109 6110 6111 6112 6115 6116 6201 6202 6203 6204 6205 6206 6209 6210 6211 6212 6214 6301 6302 6303 6304 6307 6309 6402 6403 6404 6405 6505 6601 6911 6912 7013 7113 7117 7323 8211 8215 8509 8510 8516 8712 9004 9102 9401 9403 9404 9405 9503 9504 9505 9506 9603 9608 9619".split()
PARTNERS = "CN KR AE TR IN US GB CH JP VN BD MA BR TH PK ID MY TW UA TN EG KH RS NO ZA MX CA LK MM IL".split()
def pull(partner):
    p = [("format", "JSON"), ("freq", "A"), ("reporter", "EU27_2020"), ("partner", partner), ("flow", 1), ("indicators", "VALUE_IN_EUROS")]
    p += [("product", c) for c in CODES] + [("time", y) for y in YEARS]
    for i in range(4):
        try: d = json.load(urllib.request.urlopen(U + urllib.parse.urlencode(p), timeout=120)); break
        except Exception: time.sleep(5 * (i + 1))
    time.sleep(1); ids, size = d["id"], d["size"]
    cats = [sorted(d["dimension"][i]["category"]["index"], key=d["dimension"][i]["category"]["index"].get) for i in ids]; out = {}
    for k, v in d["value"].items():
        k, o = int(k), {}
        for n in range(len(ids) - 1, -1, -1): o[ids[n]] = cats[n][k % size[n]]; k //= size[n]
        out[o["product"], int(o["time"])] = v
    return out
total = pull("EXT_EU27_2020"); jumps, calm = [], []
for p in PARTNERS:
    S = {k: v / total[k] for k, v in pull(p).items() if total.get(k, 0) > 2e8}
    for (c, y), s in S.items():
        if (c, y - 1) in S and (c, y + 1) in S and s >= .10 and S[c, y - 1] < .35:
            (jumps if s - S[c, y - 1] >= .03 else calm).append((S[c, y - 1], s, S[c, y + 1]))
up = lambda L: sum(c > b for a, b, c in L) / len(L)
print(f"jumps {len(jumps)}: rose again {up(jumps):.0%}, rose 2+ points {sum(c >= b + .02 for a, b, c in jumps)/len(jumps):.0%}, stayed above old level {sum(c > a for a, b, c in jumps)/len(jumps):.0%}")
print(f"no jump {len(calm)}: rose {up(calm):.0%}")
