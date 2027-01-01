"""Recount every OpenAlex phrase used in the findings, in vetted ("core") journals only.
Why: OpenAlex rebuilt its index in November 2025 and began to add repository uploads, so raw 2023-2024 and 2026 counts are not alike (attack/X.md)."""
import csv, json, time, urllib.parse, urllib.request
from pathlib import Path
Q = {"all": None, "A1": '"hollow-core fiber"', "A2": '"integrated sensing and communication"', "A3": '"post-quantum"', "C2": '"electric cooking"', "C4": '"grid-forming"',
     "C4 inverter": 'inverter', "C5": '"molten salt" AND "coal-fired"', "C6": 'phosphogypsum', "D2": '"offline payment" OR "offline payments"', "D3": 'scam OR scams', "D5": '"AI agents" AND liability',
     "D6": '"platform work"', "F1": '"oral exam" OR "oral exams" OR "oral examination"', "F2": '"age verification" OR "age assurance"', "F3": '"transnational education" OR "branch campus"',
     "G2": '"electric ship" OR "battery-electric vessel" OR "all-electric ship"', "G4": '"planetary roller screw"', "H4": '"RNA pesticide" OR "RNA pesticides" OR "spray-induced gene silencing"', "H6": '"mirror life" OR "mirror bacteria" OR "mirror organisms"'}
Y = range(2022, 2027); rows = []
for k, q in Q.items():
    f = "type:article,primary_location.source.is_core:true,publication_year:2022-2026" + (f",title_and_abstract.search:{urllib.parse.quote(q)}" if q else "")
    for i in range(8):
        try: d = json.load(urllib.request.urlopen(f"https://api.openalex.org/works?filter={f}&group_by=publication_year", timeout=60)); break
        except Exception as e: time.sleep(8 * (i + 1))
    c = {int(g["key"]): g["count"] for g in d["group_by"]}; n = [c.get(y, 0) for y in Y]
    if k == "all": A = n
    s = [1e5 * a / b for a, b in zip(n, A)]
    rows.append([k, q or "all core articles", *n, *(round(x, 2) for x in s), round(s[4] / s[1], 2) if s[1] else ""]); print(rows[-1], flush=True); time.sleep(2)
with open(Path(__file__).parent / "papers_core_recheck.csv", "w", newline="") as f:
    csv.writer(f).writerows([["finding", "phrase", *Y, *(f"per100k_{y}" for y in Y), "share_2026_over_2023"], *rows])
