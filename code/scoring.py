"""Score the hypotheses and estimates defined in PLAN.md. Standard library only.

    python code/scoring.py skill|h1|h2|sleep|directions [--root REPO]
    python code/scoring.py h3 --data FOLDER
    python -m unittest discover -s code/tests

It only reads files. Choices PLAN.md leaves open are listed in protocol/AMBIGUITIES.md.
"""
import argparse, csv, math, random, statistics as st, sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path

import backtest

KUWAIT = timezone(timedelta(hours=3))
START_FILE = Path("protocol") / "START_DATE"
PLANNED, FALLBACK = date(2027, 1, 4), date(2027, 1, 11)     # PLAN.md section 5: the second if phone logging is late


def start_date(root):
    """Monday of week 1. The phone program moves it to PLANNED once the practice run has worked in time."""
    day = date.fromisoformat((Path(root) / START_FILE).read_text(encoding="utf-8").strip())
    if day not in (PLANNED, FALLBACK):
        raise ValueError(f"{START_FILE} must be {PLANNED} or {FALLBACK}")
    return datetime(day.year, day.month, day.day, tzinfo=KUWAIT)


START = start_date(Path(__file__).resolve().parents[1])
H1_DEADLINE, H2_DEADLINE = (START + timedelta(weeks=w, seconds=-1) for w in (8, 24))   # last second of the week
DECAY = 0.9                                  # per week of age
H1_SKILLS, H1_TESTS, H1_ITEMS = 16, 6, 10     # tests per skill, questions per test
H1_N, H1_MAX_RATIO, H1_ALPHA = 80, 0.95, 0.20 # AI error at least 5% lower than every one of the ten rivals
H2_PAIRS, H2_ITEMS, H2_DELAY_DAYS, H2_MINUTES = 30, 30, 7, 45
H2_MIN_GAIN, H2_ALPHA = 5, 0.025             # percentage points; one-sided p
H2_UNFINISHED, H2_MAX_UNFINISHED = -10, 3    # points for an unfinished pair; no pass with more of them than this
H2_MIN_ITEMS, H2_FIXED_DAYS = 20, 4          # after leaving out practised questions; coin flip to last fixed session
H3_PERCENTILE, H3_MIN_YEARS = 0.99, 8
DRAWS, MIN_SLEEP, SIGN_FLIPS = 10_000, 7, 100_000
STAY = "carry on as now"                     # the option of changing nothing; it scores zero


# ---------- reading ----------

def when(text):
    t = datetime.fromisoformat(text)
    if t.tzinfo is None:
        raise ValueError(f"time needs a UTC offset: {text!r}")
    return t


def score(row):
    correct, total = int(row["correct"]), int(row["total"])
    if not 0 <= correct <= total or total == 0:
        raise ValueError(f"impossible score {correct}/{total} in entry {row.get('entry_id')}")
    return Fraction(correct, total)


def current(rows):
    """Drop rows superseded by a later correction. The rows themselves are never changed."""
    seen, replaced = set(), set()
    for r in rows:
        eid, target = r["entry_id"], r.get("corrects")
        if not eid or eid in seen:
            raise ValueError(f"missing or repeated entry_id: {eid!r}")
        if target:
            if target not in seen:
                raise ValueError(f"{eid} corrects {target}, which is not an earlier entry")
            if target in replaced:
                raise ValueError(f"{target} is corrected twice; correct the latest entry instead")
            replaced.add(target)
        seen.add(eid)
    return [r for r in rows if r["entry_id"] not in replaced]


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        rows = []
        for r in csv.DictReader(fh):
            if None in r or None in r.values():
                raise ValueError(f"{path}: wrong number of columns in {r}")
            rows.append({k: v.strip() for k, v in r.items()})
        return rows


def table(path, heading):
    """Rows of the first table under '## heading' in a markdown file."""
    inside, header, rows = False, None, []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("## "):
            inside = line == f"## {heading}"
        elif inside and line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if header is None:
                header = cells
            elif not all(c and set(c) <= set("-:") for c in cells):
                if len(cells) != len(header):
                    raise ValueError(f"wrong number of columns: {line}")
                rows.append(dict(zip(header, cells)))
    if header is None:
        raise ValueError(f"no {heading} table in {path}")
    return rows


def read_predictions(path):
    """Read the table under '## Predictions' in ledger.md."""
    return table(path, "Predictions")


def read_skills(path):
    return [r["skill"] for r in table(path, "Tested skills")]


# ---------- section 4: skill ----------

def skills(tests, as_of):
    """Beta(a, b) per skill from Beta(1, 1). Results after as_of are ignored."""
    ab = defaultdict(lambda: [1.0, 1.0])
    for r in current(tests):
        s, age = score(r), as_of - when(r["tested_at"])
        if age < timedelta(0):
            continue
        weight = DECAY ** (age / timedelta(weeks=1))
        ab[r["skill"]][0] += weight * int(r["correct"])
        ab[r["skill"]][1] += weight * (int(r["total"]) - int(r["correct"]))
    return {k: {"a": a, "b": b, "mean": a / (a + b),
                "sd": math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))}
            for k, (a, b) in sorted(ab.items())}


# ---------- H1 ----------

def sign_flip_p(diffs, draws=SIGN_FLIPS, seed=0):
    """One-sided paired sign-flip test: the chance of a sum at least this large if every
    difference were equally likely to have either sign. Uses random flips, fixed seed."""
    rng, observed, hits = random.Random(seed), math.fsum(diffs), 0
    for _ in range(draws):
        bits = rng.getrandbits(len(diffs))
        flipped = sum(d if bits >> i & 1 else -d for i, d in enumerate(diffs))
        hits += flipped >= observed - 1e-9
    return (hits + 1) / (draws + 1)


def scheduled(tests, names, start=START, deadline=H1_DEADLINE, items=H1_ITEMS):
    """(tests that belong to H1 in time order, number refused). Refused tests change nothing, not even the rivals."""
    kept, count = [], defaultdict(int)
    tests = sorted(current(tests), key=lambda r: when(r["tested_at"]))
    for r in tests:
        score(r)
        if r["skill"] in names and start <= when(r["tested_at"]) <= deadline and int(r["total"]) == items \
                and count[r["skill"]] < H1_TESTS:
            count[r["skill"]] += 1
            kept.append(r)
    ids = [r["test_id"] for r in kept]
    if len(set(ids)) != len(ids):
        raise ValueError("a test_id has more than one current result")
    return kept, len(tests) - len(kept)


def rivals(known, skill, made, tested):
    """The ten formulas of PLAN.md section 3 for one test. `known` is {skill: [(time, share correct, correct, total)]}."""
    weeks = lambda a, b: (b - a) / timedelta(weeks=1)
    clip = lambda x: min(max(x, 0.0), 1.0)
    own = {k: st.fmean(m[1] for m in v) for k, v in known.items()}
    everyone = st.fmean(own.values())

    def trend(marks):
        x = [weeks(marks[0][0], m[0]) for m in marks]
        spread = sum((v - st.fmean(x)) ** 2 for v in x)
        return sum((v - st.fmean(x)) * (m[1] - st.fmean(n[1] for n in marks)) for v, m in zip(x, marks)) / spread if spread else 0.0

    mine, halfway = known[skill], (own[skill] + everyone) / 2
    age = st.fmean(weeks(m[0], tested) for m in mine)
    a = 1 + sum(DECAY ** weeks(m[0], made) * m[2] for m in mine)
    b = 1 + sum(DECAY ** weeks(m[0], made) * (m[3] - m[2]) for m in mine)
    out = {"beta": a / (a + b), "last_score": mine[-1][1]}
    out |= {f"halfway_plus_{g}": halfway + g / 100 * age for g in (0, 2, 4, 6, 8)}
    out |= {f"overall_plus_{g}": everyone + g / 100 * age for g in (0, 4)}
    out["measured_growth"] = halfway + (trend(mine) + st.fmean(trend(v) for v in known.values())) / 2 * age
    return {k: clip(v) for k, v in out.items()}


def h1(tests, predictions, names, start=START, deadline=H1_DEADLINE, items=H1_ITEMS, needed=H1_N, draws=SIGN_FLIPS):
    """AI mean absolute error against ten fixed formulas (PLAN.md section 3).

    `names` are the tested skills in the ledger. Tests outside the schedule are refused. A guess counts only if it was
    recorded after the latest earlier mark in its skill and before the test. The first guess in the file stands.
    """
    tests, refused = scheduled(tests, names, start, deadline, items)
    first, repeats, clock = {}, 0, None
    for p in predictions:                               # file order, not typed time: a row added later cannot go first
        made = when(p["recorded_at"])
        if clock and made < clock:
            raise ValueError(f"prediction for {p['test_id']} has an earlier time than the row above it")
        clock = made
        if p["test_id"] in first:
            repeats += 1
        else:
            first[p["test_id"]] = p
    used, known, outside = [], defaultdict(list), {"no_prediction": 0, "late_prediction": 0, "early_prediction": 0, "first_test_in_skill": 0}
    for r in tests:
        tested, p = when(r["tested_at"]), first.get(r["test_id"])
        earlier = known[r["skill"]]
        if not earlier:
            outside["first_test_in_skill"] += 1
        elif p is None:
            outside["no_prediction"] += 1
        else:
            guess, made = float(p["predicted"]), when(p["recorded_at"])
            if not 0 <= guess <= 1:
                raise ValueError(f"prediction for {r['test_id']} is not between 0 and 1")
            if p["skill"] != r["skill"]:
                raise ValueError(f"prediction and result for {r['test_id']} name different skills")
            if made >= tested:
                outside["late_prediction"] += 1
            elif made <= earlier[-1][0]:
                outside["early_prediction"] += 1
            else:
                seen = {k: [m for m in v if m[0] <= made] for k, v in known.items()}
                actual = float(score(r))
                used.append((abs(guess - actual), {k: abs(v - actual) for k, v in
                                                   rivals({k: v for k, v in seen.items() if v}, r["skill"], made, tested).items()}))
        earlier.append((tested, float(score(r)), int(r["correct"]), int(r["total"])))
    out = {"n": len(used), "needed": needed, **outside, "tests_refused": refused, "repeat_predictions_ignored": repeats}
    if used:
        ai = st.fmean(e for e, _ in used)
        errors = {k: st.fmean(o[k] for _, o in used) for k in used[0][1]}
        out |= {"ai_mae": ai, "rival_mae": {k: round(v, 4) for k, v in errors.items()}}
    if len(names) != H1_SKILLS or len(used) < needed:
        return out | {"verdict": "incomplete"}
    if any(ai > H1_MAX_RATIO * e + 1e-12 for e in errors.values()):
        return out | {"verdict": "fail"}
    p = {k: sign_flip_p([o[k] - e for e, o in used], draws) for k in errors}
    return out | {"p": p, "verdict": "pass" if max(p.values()) < H1_ALPHA else "fail"}


# ---------- H2 ----------

def pair_difference(assignment, results):
    """(AI-method score minus fixed-method score in points, reason the pair is broken or None).

    Returns None if the pair is not finished, or if more than 10 questions were left out of a test.
    """
    topics = (assignment["topic_1"], assignment["topic_2"])
    if assignment["coin"] not in ("heads", "tails") or topics[0] == topics[1]:
        raise ValueError(f"pair {assignment['pair_id']}: bad coin or identical topics")
    by_topic = {}
    for r in results:
        if r["topic"] not in topics or r["topic"] in by_topic:
            raise ValueError(f"pair {assignment['pair_id']}: unexpected result for {r['topic']!r}")
        by_topic[r["topic"]] = r
    if len(by_topic) < 2 or any(int(r["total"]) < H2_MIN_ITEMS for r in results):
        return None
    ai, fixed = (by_topic[t] for t in (topics if assignment["coin"] == "heads" else topics[::-1]))
    for r in (ai, fixed):
        if Fraction(r["study_minutes"]) <= 0:
            raise ValueError(f"pair {assignment['pair_id']}: study_minutes must be above zero")
    broken = None
    if when(assignment["assigned_at"]) < when(assignment["tests_written_at"]):
        broken = "coin was flipped before the tests were written"
    if any(Fraction(r["study_minutes"]) != H2_MINUTES for r in (ai, fixed)):
        broken = f"study time was not {H2_MINUTES} minutes for each topic"
    for r in (ai, fixed):
        ended, tested = when(r["study_ended_at"]), when(r["tested_at"])
        # study_minutes is a total, so the start time catches only certain violations
        start = ended - timedelta(minutes=float(r["study_minutes"]))
        if int(r["total"]) > H2_ITEMS:
            broken = f"test had more than {H2_ITEMS} items"
        elif (tested.date() - ended.date()).days != H2_DELAY_DAYS:
            broken = f"not tested {H2_DELAY_DAYS} days after study"
        elif start < max(when(assignment["assigned_at"]), when(assignment["tests_written_at"])):
            broken = "study began before the coin flip or the tests"
    if (when(fixed["study_ended_at"]).date() - when(assignment["assigned_at"]).date()).days < H2_FIXED_DAYS:
        broken = f"fixed method ended less than {H2_FIXED_DAYS} days after the coin flip"
    return 100 * (score(ai) - score(fixed)), broken


def h2(assignments, results, now, deadline=H2_DEADLINE):
    """The first 30 assigned pairs, as section 6 step 6 says.

    A broken pair, including one that reuses a topic from an earlier pair, counts as its difference
    or zero, whichever is lower. Once the deadline (the end of week 24) has passed, every unfinished
    pair counts as -10 points, and more than 3 of them rule out a pass. The average of finished pairs is printed but never affects the verdict.
    """
    if any(a.get("corrects") for a in assignments):
        raise ValueError("a coin flip, topic or pair number cannot be corrected; leave the pair unfinished")
    current(assignments)                                 # still checks the entry_ids
    ids = [a["pair_id"] for a in assignments]
    if ids != [str(i + 1) for i in range(len(ids))]:
        raise ValueError("pairs must be numbered 1, 2, 3 ... in order, with no gaps")
    times = [when(a["assigned_at"]) for a in assignments]
    if times != sorted(times):
        raise ValueError("a pair has an earlier coin flip than the one above it")
    by_pair, late = defaultdict(list), 0
    for r in current(results):
        if r["pair_id"] not in ids:
            raise ValueError(f"result without an assignment: {r['pair_id']}")
        if when(r["tested_at"]) > deadline:
            late += 1
        else:
            by_pair[r["pair_id"]].append(r)
    diffs, broken, half, used = {}, {}, [], set()
    for a in assignments[:H2_PAIRS]:
        topics = {" ".join(a[t].casefold().split()) for t in ("topic_1", "topic_2")}
        repeated, used = topics & used, used | topics
        found = pair_difference(a, by_pair[a["pair_id"]])
        if found:
            diff, reason = found
            if repeated:
                reason = "topic already used in an earlier pair"
            if reason:
                broken[a["pair_id"]], diff = reason, min(diff, 0)
            diffs[a["pair_id"]] = diff
        elif by_pair[a["pair_id"]]:
            half.append(a["pair_id"])
    unfinished = H2_PAIRS - len(diffs)
    out = {"differences": {k: round(float(v), 2) for k, v in diffs.items()}, "broken": broken,
           "ties": sum(v == 0 and k not in broken for k, v in diffs.items()),
           "unfinished": unfinished, "started_but_not_finished": half,
           "results_after_deadline_ignored": late,
           "extra_pairs_ignored": max(0, len(ids) - H2_PAIRS)}
    if unfinished and now <= deadline:
        return out | {"verdict": "incomplete"}
    values = list(diffs.values()) + [Fraction(H2_UNFINISHED)] * unfinished
    mean, p_value = sum(values) / H2_PAIRS, sign_flip_p([float(v) for v in values])
    passed = mean >= H2_MIN_GAIN and p_value < H2_ALPHA and unfinished <= H2_MAX_UNFINISHED
    return out | {"mean_gain": float(mean), "p": p_value, "verdict": "pass" if passed else "fail",
                  "finished_pairs_only_mean_NOT_used_for_verdict":
                      float(sum(diffs.values()) / len(diffs)) if diffs else None}


# ---------- H3 ----------

def random_rankings(panels, draws=DRAWS, seed=0):
    """Mean excess outcome of the top 20 under random rankings, one value per draw.

    `panels` holds (top occupations, {occupation: outcome}) per test year. Each draw moves
    whole score histories between occupations present in the same test years, and uses the
    same shuffle in every year, so overlapping years stay as related as they really are.
    """
    present = defaultdict(list)
    for year, (_, outcome) in enumerate(panels):
        for c in outcome:
            present[c].append(year)
    groups = defaultdict(list)
    for c, seen in present.items():
        groups[tuple(seen)].append(c)
    averages = [st.fmean(outcome.values()) for _, outcome in panels]
    rng, scores = random.Random(seed), []
    for _ in range(draws):
        moved = {}
        for members in groups.values():
            moved.update(zip(members, rng.sample(members, len(members))))
        scores.append(st.fmean(sum(outcome[moved[c]] for c in top) / len(top) - avg
                               for (top, outcome), avg in zip(panels, averages)))
    return scores


def h3(data, unchanged, draws=DRAWS):
    """H3 passes only if the signal wins twice: with all jobs, and with only the `unchanged` ones.

    Takes the output of backtest.load() and backtest.unchanged_jobs(). Gives no scores until every
    year from 2010 to 2025 is there and 8 test years are usable both times.
    """
    data, missing = backtest.select(data)
    if missing:
        return {"missing_years": missing, "verdict": "incomplete"}
    out = {"all_jobs": h3_once(data, draws), "unchanged_jobs_only": h3_once(
        {y: {c: v for c, v in rows.items() if c in unchanged} for y, rows in data.items()}, draws)}
    verdicts = {o["verdict"] for o in out.values()}
    if "incomplete" in verdicts:
        return {k: {"test_years": o["test_years"]} for k, o in out.items()} | {"verdict": "incomplete"}
    return out | {"verdict": "pass" if verdicts == {"pass"} else "fail"}


def h3_once(data, draws):
    """Shortage signal against momentum and random rankings on one set of jobs."""
    results = backtest.run(data)
    found = len(results.get("shortage", []))
    if found < H3_MIN_YEARS:
        return {"test_years": found, "verdict": "incomplete"}
    panels, lost = [], {}
    for year, kept, rules, outcome, lost[year] in backtest.years(data):
        order = sorted(range(len(kept)), key=rules["shortage"].__getitem__, reverse=True)
        panels.append(([kept[i] for i in order[:backtest.TOP_N]], dict(zip(kept, outcome))))
    ours, theirs = (st.fmean(r[1] for r in results[k]) for k in ("shortage", "momentum"))
    bar = sorted(random_rankings(panels, draws))[math.ceil(H3_PERCENTILE * draws) - 1]
    return {"shortage": ours, "momentum": theirs, "random_99th_percentile": bar,
            "test_years": len(panels), "occupations_dropped": lost,
            "verdict": "pass" if ours > theirs and ours > bar + 1e-12 else "fail"}


# ---------- section 4: directions ----------

def directions(rows, draws=DRAWS, seed=0):
    """Share of draws in which each direction has the highest V = p*B - C.

    B and C are compared with carrying on as now, so that option is always added and scores zero.
    The maximum loss is a gate the owner applies first; it is not checked here.
    """
    if len({(r["period"], r["money_unit"]) for r in rows}) > 1:
        raise ValueError("all directions need the same period and money unit")
    if any(r["direction"].casefold() == STAY for r in rows):
        raise ValueError(f"leave out {STAY!r}; it is added automatically and scores zero")
    if rows:
        rows = rows + [{"direction": STAY} | {f"{k}_{end}": "0" for k in "pbc" for end in ("low", "high")}]
    names = [r["direction"] for r in rows]
    if len(set(names)) != len(names):
        raise ValueError("a direction is listed twice")
    ranges = []
    for r in rows:
        bounds = [(float(r[f"{k}_low"]), float(r[f"{k}_high"])) for k in "pbc"]
        if any(not lo <= hi for lo, hi in bounds) or not 0 <= bounds[0][0] <= bounds[0][1] <= 1:
            raise ValueError(f"bad range for {r['direction']}")
        ranges.append(bounds)
    if not rows:
        return {}
    rng, firsts, totals = random.Random(seed), [0.0] * len(rows), [0.0] * len(rows)
    for _ in range(draws):
        values = []
        for bounds in ranges:
            p, b, c = (rng.uniform(lo, hi) for lo, hi in bounds)
            values.append(p * b - c)
        best = [i for i, v in enumerate(values) if v == max(values)]
        for i in best:                       # an exact tie shares the draw
            firsts[i] += 1 / len(best)
        for i, v in enumerate(values):
            totals[i] += v
    return {n: {"first": firsts[i] / draws, "mean_v": totals[i] / draws} for i, n in enumerate(names)}


# ---------- section 7: sleep ----------

def sleep(daily):
    """Average logged sleep per Monday-to-Sunday week."""
    weeks, seen = defaultdict(list), set()
    for r in current(daily):
        d = date.fromisoformat(r["date"])
        if d in seen:
            raise ValueError(f"{d} is logged twice; use a correction")
        seen.add(d)
        if r["sleep_hours"]:
            hours = float(r["sleep_hours"])
            if not 0 <= hours <= 24:
                raise ValueError(f"impossible sleep on {d}: {hours}")
            weeks[d - timedelta(days=d.weekday())].append(hours)
    return {str(w): {"days_logged": len(h), "average": st.fmean(h),
                     "reduce_workload": st.fmean(h) < MIN_SLEEP}
            for w, h in sorted(weeks.items())}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Score PLAN.md hypotheses and estimates.")
    ap.add_argument("what", choices=["skill", "h1", "h2", "h3", "sleep", "directions"])
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--data", help=f"folder with oews_2010.csv to oews_2025.csv and {backtest.CROSSWALK}, for h3")
    a = ap.parse_args(argv)
    raw = a.root / "human-model" / "raw"
    try:
        if a.what == "skill":
            out = skills(read_csv(raw / "tests.csv"), datetime.now(timezone.utc))
        elif a.what == "h1":
            ledger = a.root / "human-model" / "ledger.md"
            out = h1(read_csv(raw / "tests.csv"), read_predictions(ledger), read_skills(ledger))
        elif a.what == "h2":
            out = h2(read_csv(raw / "h2_assignments.csv"), read_csv(raw / "h2_results.csv"),
                     datetime.now(timezone.utc))
        elif a.what == "sleep":
            out = sleep(read_csv(raw / "daily.csv"))
        elif a.what == "directions":
            out = directions(read_csv(a.root / "world" / "directions.csv"))
        else:
            if not a.data:
                ap.error("h3 needs --data")
            out = h3(backtest.load(a.data), backtest.unchanged_jobs(a.data))
    except FileNotFoundError as e:
        sys.exit(f"No data yet: {e.filename} does not exist.")
    except ValueError as e:
        sys.exit(f"Cannot score: {e}")
    for k, v in out.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
