"""Walk-forward backtest of direction-picking rules on BLS OEWS national data (United States only).

Needs one file per year for 2010 to 2025, named oews_2010.csv to oews_2025.csv. Other years are ignored.
Not to be run on real data before PLAN.md is frozen.
"""
import csv, math, statistics as st, sys
from pathlib import Path

LOOKBACK, HORIZON, TOP_N, MIN_EMP = 3, 3, 20, 10_000
DATA_YEARS = range(2010, 2026)      # gives the 10 test years 2013 to 2022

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
        past, future = t - LOOKBACK, t + HORIZON
        if past not in data or future not in data:
            continue
        # `codes` uses only year t and earlier. `kept` looks ahead: an occupation with no usable
        # figure at t + 3 has no outcome, so it is dropped here and counted.
        codes = [c for c, (e, _) in data[t].items() if c in data[past] and e >= MIN_EMP]
        kept = [c for c in codes if c in data[future]]
        if len(kept) <= TOP_N:
            continue
        emp_g = [math.log(data[t][c][0] / data[past][c][0]) for c in kept]
        wage_g = [math.log(data[t][c][1] / data[past][c][1]) for c in kept]
        outcome = [math.log(math.prod(data[future][c]) / math.prod(data[t][c])) for c in kept]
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
