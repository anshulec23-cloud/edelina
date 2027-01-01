"""Walk-forward backtest of direction-picking rules on BLS OEWS national data (United States only).

Needs one file per year for 2010 to 2025, named oews_2010.csv to oews_2025.csv. Other years are ignored.
H3 also needs the BLS "2010 SOC to 2018 SOC" crosswalk, saved as CSV under the name in CROSSWALK.
Not to be run on real data before PLAN.md is frozen.
"""
import csv, math, re, statistics as st, sys
from collections import defaultdict
from pathlib import Path

LOOKBACK, GAP, HORIZON, TOP_N, MIN_EMP = 3, 2, 3, 20, 10_000     # GAP: each file pools three years of surveys
DATA_YEARS = range(2010, 2026)      # gives the 8 test years 2013 to 2020
CROSSWALK = "soc_2010_to_2018_crosswalk.csv"

def num(s):
    try:
        v = float(s.replace(",", ""))
        return v if v > 0 else None
    except ValueError:          # BLS marks missing values with symbols
        return None

def load(folder):
    data = {}
    for f in sorted(Path(folder).glob("oews_*.csv")):
        year, rows = int(f.stem.split("_")[1]), {}
        if year in data:
            raise ValueError(f"two files for {year}")
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                r = {k.strip().lower(): (v or "").strip() for k, v in r.items() if k}
                if not {"o_group", "occ_group", "group"} & set(r):
                    raise ValueError(f"{f.name}: no group column, so totals cannot be told from occupations")
                group = r.get("o_group") or r.get("occ_group") or r.get("group") or ""
                emp, wage = num(r.get("tot_emp", "")), num(r.get("a_median", ""))
                if group.lower() in ("major", "minor", "broad", "total") or not (emp and wage):
                    continue
                if r["occ_code"] in rows:    # a file split by area or industry
                    raise ValueError(f"{f.name}: {r['occ_code']} appears twice; use the national file")
                rows[r["occ_code"]] = (emp, wage)
        if not rows:                # otherwise the year would vanish without a word
            raise ValueError(f"{f.name}: no usable occupations; check the column names")
        data[year] = rows
    return data

def unchanged_jobs(folder):
    """Codes the BLS crosswalk maps one-to-one onto themselves: not split, merged or recoded.

    It cannot show a job whose definition changed while its code and mapping stayed the same.
    """
    with (Path(folder) / CROSSWALK).open(encoding="utf-8-sig", newline="") as fh:
        rows = [[" ".join(c.split()).lower() for c in r] for r in csv.reader(fh)]
    top = next((i for i, r in enumerate(rows) if {"2010 soc code", "2018 soc code"} <= set(r)), None)
    if top is None:
        raise ValueError(f"{CROSSWALK}: no columns named '2010 SOC Code' and '2018 SOC Code'")
    columns = [rows[top].index(f"{y} soc code") for y in (2010, 2018)]
    to_new, to_old = defaultdict(set), defaultdict(set)
    for r in rows[top + 1:]:
        old, new = (re.search(r"\d\d-\d{4}", r[i]) if i < len(r) else None for i in columns)
        if old and new:
            to_new[old[0]].add(new[0])
            to_old[new[0]].add(old[0])
        elif old or new:            # guessing here could hide a changed job
            raise ValueError(f"{CROSSWALK}: a row has only one code: {r}")
    same = {c for c in to_new if to_new[c] == {c} and to_old[c] == {c}}
    if not same:
        raise ValueError(f"{CROSSWALK}: no unchanged jobs found; check the file")
    return same

def select(data):
    """The required years only, and a list of those missing."""
    return ({y: data[y] for y in DATA_YEARS if y in data}, [y for y in DATA_YEARS if y not in data])

def z(xs):
    m, s = st.fmean(xs), st.pstdev(xs) or 1.0
    return [(x - m) / s for x in xs]

def ranks(xs):
    order = sorted(range(len(xs)), key=xs.__getitem__)
    out, i = [0.0] * len(xs), 0
    while i < len(order):       # ties share the average rank
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in order[i:j + 1]:
            out[k] = (i + j) / 2
        i = j + 1
    return out

def years(data):
    """Yield (year, occupations kept, rule scores, outcomes, number dropped) per test year."""
    for t in sorted(data):
        past, base, future = t - LOOKBACK, t + GAP, t + GAP + HORIZON
        if any(y not in data for y in (past, base, future)):
            continue
        # An occupation needs the same code and usable figures at t - 3, t, t + 2 and t + 5. Without
        # the first it has no score, without the last two no outcome. Either way it is dropped and counted.
        codes = [c for c, (e, _) in data[t].items() if e >= MIN_EMP]
        kept = [c for c in codes if all(c in data[y] for y in (past, base, future))]
        if len(kept) <= TOP_N:
            continue
        emp_g = [math.log(data[t][c][0] / data[past][c][0]) for c in kept]
        wage_g = [math.log(data[t][c][1] / data[past][c][1]) for c in kept]
        outcome = [math.log(math.prod(data[future][c]) / math.prod(data[base][c])) for c in kept]
        rules = {   # fixed in advance: nothing is fitted
            "shortage": [a + b for a, b in zip(z(emp_g), z(wage_g))],
            "momentum": emp_g,
            "high_pay": [data[t][c][1] for c in kept],
        }
        yield t, kept, rules, outcome, len(codes) - len(kept)

def run(data):
    results = {}
    for t, kept, rules, outcome, dropped in years(data):
        for name, score in rules.items():
            top = sorted(range(len(kept)), key=score.__getitem__, reverse=True)[:TOP_N]
            excess = st.fmean(outcome[i] for i in top) - st.fmean(outcome)
            ra, rb = ranks(score), ranks(outcome)
            rho = st.correlation(ra, rb) if len(set(ra)) > 1 and len(set(rb)) > 1 else 0.0
            results.setdefault(name, []).append((t, excess, rho, dropped))
    return results

if __name__ == "__main__":
    try:
        data, missing = select(load(sys.argv[1] if len(sys.argv) > 1 else "data"))
    except ValueError as e:
        sys.exit(f"Cannot run: {e}")
    if missing:
        sys.exit(f"Need oews_YEAR.csv for every year {DATA_YEARS[0]}-{DATA_YEARS[-1]}. Missing: {missing}")
    res = run(data)
    if not res:
        sys.exit(f"No test year has more than {TOP_N} usable occupations.")
    for name, rows in res.items():
        print(f"\n{name}")
        for t, ex, rho, dropped in rows:
            print(f"  {t}: top{TOP_N} excess {ex:+.3f}  rank_corr {rho:+.2f}  dropped {dropped}")
        print(f"  MEAN: excess {st.fmean(r[1] for r in rows):+.3f}  rank_corr {st.fmean(r[2] for r in rows):+.2f}")
