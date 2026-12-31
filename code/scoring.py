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

DECAY = 0.9                                  # per week of age
H1_N, H1_MAX_RATIO, H1_ALPHA = 40, 0.9, 0.05  # AI error at least 10% lower, and p below 0.05
H2_PAIRS, H2_WINS, H2_DELAY_DAYS = 20, 15, 7
DRAWS, MIN_SLEEP, SIGN_FLIPS = 10_000, 7, 100_000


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


def read_predictions(path):
    """Read the table under '## Predictions' in ledger.md."""
    inside, header, rows = False, None, []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("## "):
            inside = line == "## Predictions"
        elif inside and line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if header is None:
                header = cells
            elif not all(c and set(c) <= set("-:") for c in cells):
                if len(cells) != len(header):
                    raise ValueError(f"wrong number of columns: {line}")
                rows.append(dict(zip(header, cells)))
    if header is None:
        raise ValueError(f"no Predictions table in {path}")
    return rows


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


def h1(tests, predictions):
    """AI mean absolute error against the section 4 Beta estimate for the same skill.

    Uses the first 40 eligible tests in test order. Eligible: predicted before the test,
    and the skill already had a result when the prediction was recorded.
    """
    tests = sorted(current(tests), key=lambda r: when(r["tested_at"]))
    ids = [r["test_id"] for r in tests]
    if len(set(ids)) != len(ids):
        raise ValueError("a test_id has more than one current result")
    history = [r | {"corrects": ""} for r in tests]      # corrections are already applied
    first, repeats = {}, 0
    for p in sorted(predictions, key=lambda p: when(p["recorded_at"])):
        if p["test_id"] in first:
            repeats += 1
        else:
            first[p["test_id"]] = p
    pairs = []
    skipped = {"no_prediction": 0, "late_prediction": 0, "no_earlier_score": 0}
    for r in tests:
        actual, p = float(score(r)), first.get(r["test_id"])
        if p is None:
            skipped["no_prediction"] += 1
            continue
        guess = float(p["predicted"])
        if not 0 <= guess <= 1:
            raise ValueError(f"prediction for {r['test_id']} is not between 0 and 1")
        if p["skill"] != r["skill"]:
            raise ValueError(f"prediction and result for {r['test_id']} name different skills")
        made = when(p["recorded_at"])
        if made >= when(r["tested_at"]):
            skipped["late_prediction"] += 1
            continue
        known = skills(history, made).get(r["skill"])    # ignores results after `made`
        if known is None:
            skipped["no_earlier_score"] += 1
        else:
            pairs.append((abs(guess - actual), abs(known["mean"] - actual)))
    used = pairs[:H1_N]
    out = {"n": len(used), "needed": H1_N, "eligible": len(pairs), **skipped,
           "repeat_predictions_ignored": repeats,
           "predictions_without_result": len(set(first) - set(ids))}
    if used:
        ai, beta = (st.fmean(col) for col in zip(*used))
        out |= {"ai_mae": ai, "beta_mae": beta}
    if len(used) < H1_N:
        return out | {"verdict": "incomplete"}
    p_value = sign_flip_p([b - a for a, b in used])
    passed = ai <= H1_MAX_RATIO * beta + 1e-12 and p_value < H1_ALPHA
    return out | {"p": p_value, "verdict": "pass" if passed else "fail"}


# ---------- H2 ----------

def binom_tail(n, k, p):
    """P(at least k wins in n)."""
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


def pair_outcome(assignment, results):
    """win, tie, loss, pending, or 'broken: reason'. Only a win counts towards H2."""
    topics = (assignment["topic_1"], assignment["topic_2"])
    if assignment["coin"] not in ("heads", "tails") or topics[0] == topics[1]:
        raise ValueError(f"pair {assignment['pair_id']}: bad coin or identical topics")
    by_topic = {}
    for r in results:
        if r["topic"] not in topics or r["topic"] in by_topic:
            raise ValueError(f"pair {assignment['pair_id']}: unexpected result for {r['topic']!r}")
        by_topic[r["topic"]] = r
    if len(by_topic) < 2:
        return "pending"
    ai, fixed = (by_topic[t] for t in (topics if assignment["coin"] == "heads" else topics[::-1]))
    if Fraction(ai["study_minutes"]) != Fraction(fixed["study_minutes"]):
        return "broken: unequal study time"
    for r in (ai, fixed):
        ended, tested = when(r["study_ended_at"]), when(r["tested_at"])
        if (tested.date() - ended.date()).days != H2_DELAY_DAYS:
            return f"broken: not tested {H2_DELAY_DAYS} days after study"
        # study_minutes is a total, so this catches only certain violations
        start = ended - timedelta(minutes=float(r["study_minutes"]))
        if start < max(when(assignment["assigned_at"]), when(assignment["tests_written_at"])):
            return "broken: study began before the coin flip or the tests"
    a, f = score(ai), score(fixed)
    return "win" if a > f else "tie" if a == f else "loss"


def h2(assignments, results):
    """The first 20 assigned pairs. Broken pairs stay in and are not wins."""
    assignments = sorted(current(assignments), key=lambda r: when(r["assigned_at"]))
    ids = [a["pair_id"] for a in assignments]
    if len(set(ids)) != len(ids):
        raise ValueError("a pair_id is assigned more than once")
    by_pair = defaultdict(list)
    for r in current(results):
        by_pair[r["pair_id"]].append(r)
    if set(by_pair) - set(ids):
        raise ValueError(f"results without an assignment: {sorted(set(by_pair) - set(ids))}")
    outcomes = {a["pair_id"]: pair_outcome(a, by_pair[a["pair_id"]]) for a in assignments[:H2_PAIRS]}
    wins = sum(o == "win" for o in outcomes.values())
    done = len(outcomes) == H2_PAIRS and "pending" not in outcomes.values()
    return {"outcomes": outcomes, "wins": wins, "needed": H2_WINS,
            "extra_pairs_ignored": max(0, len(ids) - H2_PAIRS),
            "verdict": "incomplete" if not done else "pass" if wins >= H2_WINS else "fail"}


# ---------- H3 ----------

def h3(results, rule="shortage", baseline="momentum"):
    """Takes the output of backtest.run()."""
    if not results.get(rule) or not results.get(baseline):
        return {"verdict": "incomplete"}
    ours, theirs = (st.fmean(r[1] for r in results[k]) for k in (rule, baseline))
    return {rule: ours, baseline: theirs, "test_years": len(results[rule]),
            "verdict": "pass" if ours > theirs else "fail"}


# ---------- section 4: directions ----------

def directions(rows, draws=DRAWS, seed=0):
    """Share of draws in which each direction has the highest V = p*B - C."""
    if len({(r["period"], r["money_unit"]) for r in rows}) > 1:
        raise ValueError("all directions need the same period and money unit")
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
    ap.add_argument("--data", help="folder of oews_YEAR.csv files, for h3")
    a = ap.parse_args(argv)
    raw = a.root / "human-model" / "raw"
    try:
        if a.what == "skill":
            out = skills(read_csv(raw / "tests.csv"), datetime.now(timezone.utc))
        elif a.what == "h1":
            out = h1(read_csv(raw / "tests.csv"), read_predictions(a.root / "human-model" / "ledger.md"))
        elif a.what == "h2":
            out = h2(read_csv(raw / "h2_assignments.csv"), read_csv(raw / "h2_results.csv"))
        elif a.what == "sleep":
            out = sleep(read_csv(raw / "daily.csv"))
        elif a.what == "directions":
            out = directions(read_csv(a.root / "world" / "directions.csv"))
        else:
            if not a.data:
                ap.error("h3 needs --data")
            import backtest
            out = h3(backtest.run(backtest.load(a.data)))
    except FileNotFoundError as e:
        sys.exit(f"No data yet: {e.filename} does not exist.")
    except ValueError as e:
        sys.exit(f"Cannot score: {e}")
    for k, v in out.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
