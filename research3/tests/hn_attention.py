"""Hacker News attention by bet. Rules: RULES.md. Usage: python3 hn_attention.py > hn_output.txt"""
import json, math, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
A, B = 1735689600, 1798761600            # 2025-01-01 and 2027-01-01, UTC
GROUPS = {
    "Bet 1, open chips": ["tiny tapeout", "verilog", "fpga", "asic", "chip design"],
    "Bet 2, power electronics": ["power electronics", "power supply", "buck converter", "inverter", "gallium nitride"],
    "Bet 3, faster AI": ["vllm", "gpu kernel", "cuda", "nanogpt", "inference engine"],
    "Bet 4, robot motors": ["brushless motor", "motor controller", "robot arm", "actuator", "servo"],
    "Bet 5, specifications": ["formal verification", "lean 4", "theorem prover", "tla+", "formally verified"],
    "Comparison: from scratch": ["from scratch"]}
def get(**kw):
    kw = dict(tags="story", typoTolerance="false", restrictSearchableAttributes="title", advancedSyntax="true") | kw
    url = "https://hn.algolia.com/api/v1/search_by_date?" + urllib.parse.urlencode(kw)
    for k in range(4):
        try:
            return json.load(urllib.request.urlopen(url, timeout=30))
        except Exception:
            time.sleep(2 * (k + 1))
    sys.exit("no answer: " + url)
def stories(phrase):
    out, step = {}, (B - A) // 4          # four windows, because one answer holds at most 1,000 stories
    for a in range(A, B, step):
        r = get(query=f'"{phrase}"', hitsPerPage=1000, numericFilters=f"created_at_i>={a},created_at_i<{min(a + step, B)}")
        if r["nbHits"] > 1000: print("WARNING: cut off at 1,000:", phrase, r["nbHits"])
        out |= {h["objectID"]: (h.get("points") or 0, h.get("url") or "", h["title"]) for h in r["hits"] if phrase in h["title"].lower()}
    return out
def rng(k, n):                            # Wilson 95% range
    if not n: return 0, 0
    p, z = k / n, 1.96; c = (p + z*z/2/n) / (1 + z*z/n); w = z * math.sqrt(p*(1-p)/n + z*z/4/n/n) / (1 + z*z/n)
    return max(0, c - w), c + w
def line(name, k, n):
    lo, hi = rng(k, n); print(f"{name:42s} {n:8d} stories  {k:6d} with 100+  {100*k/max(n,1):5.1f}%  ({100*lo:.1f}-{100*hi:.1f})")
from datetime import datetime, timezone
month = lambda m: int(datetime(2025 + m // 12, m % 12 + 1, 1, tzinfo=timezone.utc).timestamp())
def count(job): return get(query="", hitsPerPage=0, numericFilters=f"created_at_i>={month(job[0])},created_at_i<{month(job[0] + 1)}{job[1]}")["nbHits"]
with ThreadPoolExecutor(4) as ex:         # monthly, so that no window is estimated
    a = list(ex.map(count, [(m, "") for m in range(24)])); k = list(ex.map(count, [(m, ",points>=100") for m in range(24)]))
print("All stories per month:", a)
line("All stories, every month (bad counts)", sum(k), sum(a))
ok = [m for m in range(24) if 20000 <= a[m] <= 40000]   # the site marks large counts as not exact; see DEVIATIONS.md
print("Months used:", len(ok))
line("All stories, plausible months only", sum(k[m] for m in ok), sum(a[m] for m in ok))
with ThreadPoolExecutor(5) as ex: found = dict(zip([p for g in GROUPS.values() for p in g], ex.map(stories, [p for g in GROUPS.values() for p in g])))
for g, ps in GROUPS.items():
    s = {}
    for p in ps: s |= found[p]
    line(g, sum(v[0] >= 100 for v in s.values()), len(s))
    v = [x for x in s.values() if "youtube.com" in x[1] or "youtu.be" in x[1]]
    line("   of these, YouTube links", sum(x[0] >= 100 for x in v), len(v))
    print("   stories per phrase:", ", ".join(f"{p} {len(found[p])}" for p in ps))
s = {}
for p in GROUPS["Bet 4, robot motors"][:-1]: s |= found[p]
line("Added later: bet 4 without 'servo'", sum(v[0] >= 100 for v in s.values()), len(s))
