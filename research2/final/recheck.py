"""Attack on the job-board and US contract data. Run: python3 -I recheck.py (about a minute).
Live data, so results move. Output of 2 January 2027 is in recheck_output.txt."""
import collections, csv, html, json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, "../money/tests/job_boards.csv"))))
LINE = 174000
# \b matters: without it "ITAR" also matches "mILITARy"
US = re.compile(r"\bITAR\b|\bU\.?S\.? [Pp]erson|\bU\.?S\.? [Cc]itizen|[Ll]awful (?:U\.?S\.? )?[Pp]ermanent|[Gg]reen [Cc]ard")
CLEAR = re.compile(r"[Ss]ecurity [Cc]learance|TS/SCI|[Tt]op [Ss]ecret|[Ss]ecret clearance|DoD Secret")


def get(url, body=None):
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data, {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=90))


def board(name):
    try:
        return name, get(f"https://boards-api.greenhouse.io/v1/boards/{name}/jobs?content=true")["jobs"]
    except Exception as e:
        print("FAILED", name, e)
        return name, []


def jobs():
    priced = [r for r in ROWS if r["mid"]]
    over = {r["id"] for r in priced if float(r["mid"]) > LINE}
    print(f"saved adverts {len(ROWS)}, priced {len(priced)}, over ${LINE:,}: {len(over)} ({100*len(over)/len(priced):.1f}%)")
    total, seen_over = collections.Counter(), collections.Counter()
    with ThreadPoolExecutor(6) as pool:
        for name, adverts in sorted(pool.map(board, sorted({r["board"] for r in ROWS}))):
            c = collections.Counter()
            for a in adverts:
                text = re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(a.get("content") or "")))
                us = bool(US.search(text))
                c.update(all=1, us=us, clear=bool(CLEAR.search(text)))
                if str(a["id"]) in over:
                    seen_over.update(all=1, us=us)
            total.update(c)
            print(f"  {name:28} adverts {c['all']:4}  US-person words {c['us']:4}  clearance words {c['clear']:4}")
    n = total["all"]
    print(f"live adverts {n}: US-person words {total['us']} ({100*total['us']/n:.0f}%), clearance words {total['clear']} ({100*total['clear']/n:.0f}%)")
    print(f"over the line: {seen_over['us']} of {seen_over['all']} carry US-person words")


def contracts():
    api = "https://api.usaspending.gov/api/v2/search/"
    for code, name in [("336414", "missiles"), ("334511", "radar/navigation"), ("336611", "ships"), ("3344", "chips"),
                       ("332993", "ammunition"), ("332992", "small ammunition"), ("336412", "engines")]:
        f = {"award_type_codes": list("ABCD"), "naics_codes": {"require": [code]}}
        years = get(api + "spending_over_time/", {"group": "fiscal_year", "filters": {
            **f, "time_period": [{"start_date": "2014-10-01", "end_date": "2026-09-30"}]}})["results"]
        print(code, name, [(y["time_period"]["fiscal_year"], round(y["aggregated_amount"] / 1e9, 1)) for y in years])
        top = get(api + "spending_by_category/recipient/", {"limit": 5, "filters": {
            **f, "time_period": [{"start_date": "2025-10-01", "end_date": "2026-09-30"}]}})["results"]
        print("   top 5 in FY2026, $bn:", [(t["name"], round(t["amount"] / 1e9, 1)) for t in top])


jobs()
contracts()
