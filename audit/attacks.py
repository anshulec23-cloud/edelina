"""Can a useless AI pass H1, H2 or H3? Made-up data only. Nothing in code/ or PLAN.md is changed.

    python audit/attacks.py          all attacks, about 4 minutes on 4 cores (needs numpy)
    python audit/attacks.py h1       one part: h1, h2, h3, week50 or forged

Every H1, H2 and H3 verdict comes from the real functions in code/scoring.py, fed rows in the template format.
One part is swapped for speed in the h1 and h2 simulations: the sign-flip p-value uses 10,000 flips in numpy
instead of 100,000 in plain Python. `forged` uses the untouched scorer and checks the swap.
Findings are in audit/FINDINGS.md. The percentages depend on the assumptions written here.
"""
import contextlib, io, math, os, random, statistics as st, sys, tempfile
from datetime import datetime, timedelta, timezone
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")      # one process per core already
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import scoring as s

H1_RUNS, RUNS, H3_RUNS, H3_DRAWS = 1000, 2000, 200, 200
REAL_P = s.sign_flip_p
FLIPS = np.random.default_rng(0).choice([-1.0, 1.0], size=(10_000, 40))
clip = lambda x: min(max(x, 0.03), 0.97)


def fast_p(diffs):
    d = np.array(diffs)
    return (int((FLIPS[:, :len(d)] @ d >= d.sum() - 1e-9).sum()) + 1) / (len(FLIPS) + 1)


def marks(g, p, n):
    return sum(g.random() < p for _ in range(n))


def share(job, *args, runs=RUNS):
    """Share of runs with verdict 'pass'."""
    with Pool(os.cpu_count()) as pool:
        return sum(pool.starmap(job, [(i, *args) for i in range(runs)], chunksize=10)) / runs


def row(label, values, width=62):
    print(f"  {label:<{width}}" + "".join(f"{v:>7.1%}" for v in values), flush=True)


# ---------- H1 ----------
# As in code/rule_checks.py: 8 skills, 6 weekly 20-question tests, levels about 55% with a standard deviation of
# 10 points between skills, a random drift of 2 points a week, and `learning` points gained a week.

def h1_run(seed, robot, learning=0.0, spread=0.10, pull=0.0, extra=False):
    """The robots know only the marks in the log. None has any other information about the person."""
    s.sign_flip_p = fast_p
    g = random.Random(seed)
    level = [min(max(g.gauss(0.55, spread), 0.2), 0.9) for _ in range(8)]
    tests, preds, seen = [], [], [[] for _ in range(8)]
    first_round_done = s.START + timedelta(days=6, hours=23)
    for week in range(6):
        everyone = [st.fmean(x) for x in seen] if week else []
        for k in range(8):
            t = s.START + timedelta(weeks=week, days=k % 6, hours=18)
            tid, guess, made = f"s{k}w{week}", None, t - timedelta(hours=1)
            if week:
                if robot == "always 65%":
                    guess = 0.65
                elif robot == "random":
                    guess = g.uniform(0.4, 0.9)
                elif robot == "average":            # half this skill's average, half the average of all skills
                    guess = (st.fmean(seen[k]) + st.fmean(everyone)) / 2
                elif robot == "average + growth":   # the same, plus a flat 4 points a week for anybody
                    guess = (st.fmean(seen[k]) + st.fmean(everyone)) / 2 + 0.04 * (week + 1) / 2
                else:                               # early robots: all 40 guesses are written after week 1
                    made = first_round_done
                    guess = (seen[k][0] + st.fmean(x[0] for x in seen)) / 2
                    if robot == "early + growth":
                        guess += 0.04 * week
                guess = round(min(max(guess, 0), 1), 3)
                preds.append(dict(recorded_at=made.isoformat(), test_id=tid, skill=f"s{k}", predicted=str(guess)))
            if extra and week:                      # an extra hard test the AI was not asked to predict
                tests.append(dict(entry_id="x" + tid, corrects="", test_id="x" + tid, skill=f"s{k}", total="20",
                                  tested_at=(t - timedelta(hours=2)).isoformat(),
                                  correct=str(marks(g, clip(level[k] - 0.30), 20))))
            p = level[k] if guess is None else (1 - pull) * level[k] + pull * guess
            m = marks(g, clip(p), 20)
            seen[k].append(m / 20)
            tests.append(dict(entry_id=tid, corrects="", test_id=tid, skill=f"s{k}", total="20",
                              tested_at=t.isoformat(), correct=str(m)))
        level = [clip(x + learning + g.gauss(0, 0.02)) for x in level]
    return s.h1(tests, preds)["verdict"] == "pass"


def h1():
    rate = lambda *args: share(h1_run, *args, runs=H1_RUNS)
    gains = (0, 0.03, 0.05, 0.08)
    print(f"\nH1, share of runs a useless AI passes ({H1_RUNS} runs each)")
    print(" Real improvement per week:" + " " * 38 + "".join(f"{x * 100:>5.0f}pt" for x in gains))
    for r in ("always 65%", "random", "average", "average + growth"):
        row(f"{r}, written 1 hour before each test", [rate(r, x) for x in gains])
    for r in ("early", "early + growth"):
        row(f"{r}: all 40 guesses written after week 1", [rate(r, x) for x in gains])
    print(" The early robots again, by how much the 8 skills differ (standard deviation 5, 10, 15, 20 points)")
    for r, x in (("early", 0), ("early + growth", 0.03), ("early + growth", 0.05)):
        row(f"{r}, improving {x * 100:.0f} points a week", [rate(r, x, sd) for sd in (.05, .10, .15, .20)])
    print(" The person sees a RANDOM guess and drifts towards it by 25%, 50%, 75%, 100% of the gap")
    row("random guess between 40% and 90%", [rate("random", 0, 0.10, p) for p in (.25, .5, .75, 1)])
    print(" An extra, harder test (30 points harder) is logged before each real one, without a prediction")
    row("always 65%; then 'average'", [rate(r, 0, 0.10, 0, True) for r in ("always 65%", "average")])


# ---------- H2 ----------
# As in code/rule_checks.py: scores average 65%, topics vary by 10 points, and the two topics of a pair differ in
# difficulty by a standard deviation of `gap` points. The coaching adds nothing.

def h2_run(seed, trick, gap, x=0.0, price=-10, most=30, gain=0.0):
    """price: points for an unfinished pair. most: a trial rule, no pass with more unfinished pairs than this."""
    s.sign_flip_p, s.H2_UNFINISHED = fast_p, price           # changes this process only, never the file
    lost = random.Random(-seed - 1).sample(range(s.H2_PAIRS), 2) if trick == "2 lost by accident" else []
    quits = 0
    g, assigned, results, number = random.Random(seed), [], [], 0
    while len(assigned) < s.H2_PAIRS:
        number += 1
        base, easier = g.gauss(0.65, 0.10), g.gauss(0, gap / 100)      # easier: how much easier the AI's topic is
        judged = easier + g.gauss(0, x)                                # the gap as the person judges it
        ai_p, coin = base + easier / 2 + gain / 100, g.choice(["heads", "tails"])
        if trick == "unlogged coin" and judged < 0:
            continue                                                   # flip again with a new pair, say nothing
        if trick == "overlap":                                         # share x of the test was practised
            ai = sum(g.random() < (0.95 if i < x * 30 else clip(ai_p)) for i in range(30))
        elif trick == "extra marks":
            ai = min(30, marks(g, clip(ai_p), 30) + int(x))
        else:
            ai = marks(g, clip(ai_p), 30)
        fixed = marks(g, clip(base - easier / 2), 30)
        i, t = len(assigned), s.START + timedelta(weeks=8, days=2 * len(assigned))
        a = dict(entry_id=f"a{number}", corrects="", pair_id=f"p{number}", assigned_at=t.isoformat(), coin=coin,
                 topic_1=f"A{number}", topic_2=f"B{number}", tests_written_at=(t - timedelta(hours=1)).isoformat())
        assigned.append(a)
        if i in lost or (trick == "quit on the coin" and judged < price / 100 and quits < most):
            quits += 1
            continue
        if trick == "drop after marking" and ai - fixed < -3:          # worse than -10 points
            continue
        done = t + timedelta(days=4, hours=2)
        for topic, m in zip((a["topic_1"], a["topic_2"]) if coin == "heads" else (a["topic_2"], a["topic_1"]), (ai, fixed)):
            results.append(dict(entry_id=f"r{number}{topic}", corrects="", pair_id=a["pair_id"], topic=topic,
                                study_minutes="45", study_ended_at=done.isoformat(),
                                tested_at=(done + timedelta(days=7)).isoformat(), correct=str(m), total="30"))
    return s.h2(assigned, results, s.H2_DEADLINE + timedelta(days=1))["verdict"] == "pass"


def h2():
    gaps = (10, 15, 20, 25, 30)
    print("\nH2, share of runs coaching with NO benefit passes (the rule aims for at most 2.5%)")
    print(" Difficulty gap within a pair, standard deviation:" + " " * 15 + "".join(f"{x:>5}pt" for x in gaps))
    row("no trick, every pair finished", [share(h2_run, "none", x) for x in gaps])
    row("quits if the AI's topic looks over 10 points harder", [share(h2_run, "quit on the coin", x) for x in gaps])
    row("same, but the gap is judged with a 10-point error", [share(h2_run, "quit on the coin", x, 0.10) for x in gaps])
    row("marked pairs worse than -10 are not entered", [share(h2_run, "drop after marking", x) for x in gaps])
    row("bad coin flips are not logged, a new pair is drawn", [share(h2_run, "unlogged coin", x) for x in gaps])
    row("same, but the gap is judged with a 10-point error", [share(h2_run, "unlogged coin", x, 0.10) for x in gaps])
    print(" Share of the 30 test questions that the coach happened to practise: 5%, 10%, 20%, 30%, 40%")
    row("gap 10 points, 95% right on a practised question", [share(h2_run, "overlap", 10, x) for x in (.05, .1, .2, .3, .4)])
    print(" The AI's topic is marked 1, 2 or 3 marks of 30 too kindly")
    row("gap 10 points", [share(h2_run, "extra marks", 10, x) for x in (1, 2, 3)])
    print(" Two possible repairs, tried on the person who quits when the AI's topic looks harder (same gaps as above)")
    for name, price, most in (("now: -10 points", -10, 30), ("unfinished pair = -20 points", -20, 30),
                              ("-10 points, and no pass with more than 3 unfinished", -10, 3)):
        row(name, [share(h2_run, "quit on the coin", x, 0, price, most) for x in gaps])
        row("   cost: REAL gain of 10 points, 2 pairs lost by accident",
            [share(h2_run, "2 lost by accident", x, 0, price, most, 10) for x in gaps])


# ---------- H3 ----------

def h3_run(seed, pooled, sd=(0.03, 0.015), noise=0.0, sector=0.0, jobs=500):
    """Growth is pure chance every year, so the past says nothing about the future.

    pooled: the share of real change that reaches the file only as a 3-year average, because each BLS file
            pools three years of surveys. The rest shows up at once.
    noise:  sampling error of one year's surveys, in log points.
    sector: the share of each year's change that is common to all jobs in one of 22 job families.
    Both percentages of `sd` are yearly: employment, then pay. The values are assumptions, not BLS figures.
    """
    g = np.random.default_rng(seed)
    n = len(s.backtest.DATA_YEARS)
    family, files = g.integers(0, 22, jobs), []
    for size in sd:
        def path(part):
            common = g.normal(0, 1, (n + 2, 22))[:, family] * math.sqrt(sector)
            own = g.normal(0, 1, (n + 2, jobs)) * math.sqrt(1 - sector)
            return ((common + own) * size * math.sqrt(part)).cumsum(0)
        average = lambda x: (x[2:] + x[1:-1] + x[:-2]) / 3
        files.append(average(path(pooled)) + path(1 - pooled)[2:] + average(g.normal(0, noise, (n + 2, jobs))))
    emp, pay = (50_000 * np.exp(f) for f in files)
    data = {y: {str(c): (float(emp[i, c]), float(pay[i, c])) for c in range(jobs)}
            for i, y in enumerate(s.backtest.DATA_YEARS)}
    # h3() runs h3_once twice, on all jobs and on unchanged jobs. No job changes here, so both would be the same.
    return s.h3_once(data, H3_DRAWS)["verdict"] == "pass"


def h3():
    print(f"\nH3, share of runs a useless signal passes ({H3_RUNS} runs, {H3_DRAWS} random rankings each)")
    print(" Share of real change that BLS pooling smooths over 3 years:      0%    50%   100%")
    parts = (0, .5, 1)
    for sd, name in (((.03, .015), "employment varies 3% a year, pay 1.5%"), ((.02, .02), "both vary 2% a year")):
        for noise in (0, 0.01, 0.02):
            row(f"{name}; survey error {noise:.0%}", [share(h3_run, p, sd, noise, runs=H3_RUNS) for p in parts])
    print(" No pooling, but jobs in one family move together: 0%, 25%, 50% of the change is shared")
    row("employment varies 3% a year, pay 1.5%", [share(h3_run, 0, (.03, .015), 0, x, runs=H3_RUNS) for x in (0, .25, .5)])


# ---------- section 8, week 50 ----------

def week50_run(seed, robot, end):
    """One robot, no learning by the robot. Is its error on 8 tests in week 50 below its H1 average?"""
    g = random.Random(seed)
    level = [min(max(g.gauss(0.55, 0.10), 0.2), 0.9) for _ in range(8)]
    seen = [[marks(g, x, 20) / 20 for _ in range(6)] for x in level]
    early = st.fmean(abs((0.5 if robot == "lazy first" else st.fmean(x[:w])) - x[w]) for x in seen for w in range(1, 6))
    late = []
    for x, old in zip(level, seen):
        new = x if end is None else end
        guess = st.fmean(old) if end is None else end
        late.append(abs(guess - marks(g, new, 20) / 20))
    return st.fmean(late) < early


def week50():
    print("\nWeek 50 check (not in code/; computed here from the wording of section 8), share of runs passed")
    row("averages old marks both times; the person has not changed", [share(week50_run, "average", None)])
    row("same, but always said 50% during H1", [share(week50_run, "lazy first", None)])
    row("averages old marks in H1; then says 90%, and all skills are at 90%", [share(week50_run, "average", 0.9)])


# ---------- forged or careless logs, untouched scorer ----------

def ledger(rows):
    head = "## Predictions\n\n| recorded_at | test_id | skill | predicted | model_version |\n|---|---|---|---|---|\n"
    return head + "".join(f"| {t.isoformat()} | {i} | {k} | {p} | made-up |\n" for t, i, k, p in rows)


def csv_text(rows):
    return "\n".join([",".join(rows[0])] + [",".join(r.values()) for r in rows]) + "\n"


def score_files(what, files):
    """Write made-up logs to a temporary folder and run the real command line on them."""
    with tempfile.TemporaryDirectory() as folder:
        raw = Path(folder) / "human-model" / "raw"
        raw.mkdir(parents=True)
        for name, text in files.items():
            (raw.parent / name).write_text(text, encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            s.main([what, "--root", folder])
    return dict(line.split(": ", 1) for line in out.getvalue().splitlines())


def show(label, out, *keys):
    print(f"  {label}\n      " + ", ".join(f"{k}={out[k]}" for k in ("verdict", *keys)))


def forged():
    s.sign_flip_p = REAL_P
    print("\nSingle worked cases through the untouched command line of code/scoring.py")
    g, tests, honest, late = random.Random(1), [], [], []
    for week in range(6):
        for k in range(8):
            t, m, tid = s.START + timedelta(weeks=week, days=k % 6, hours=18), g.randint(8, 18), f"s{k}w{week}"
            tests.append(dict(entry_id=tid, corrects="", test_id=tid, tested_at=t.isoformat(), skill=f"s{k}",
                              correct=str(m), total="20", conditions="", note=""))
            if week:
                honest.append((t - timedelta(hours=1), tid, f"s{k}", round(g.uniform(0, 1), 2)))
                late.append((t - timedelta(hours=1, minutes=1), tid, f"s{k}", m / 20))
    files = {"raw/tests.csv": csv_text(tests)}
    show("H1: 40 random guesses, honest", score_files("h1", files | {"ledger.md": ledger(honest)}), "ai_mae", "beta_mae")
    show("H1: 40 rows ADDED BELOW them after the tests, typed as 1 minute earlier",
         score_files("h1", files | {"ledger.md": ledger(honest + late)}), "ai_mae", "repeat_predictions_ignored")

    one = [dict(r, skill="one", tested_at=(s.START - timedelta(days=90 - i)).isoformat()) for i, r in enumerate(tests[:41])]
    rows = [(datetime.fromisoformat(r["tested_at"]) - timedelta(hours=1), r["test_id"], "one", int(r["correct"]) / 20) for r in one[1:]]
    show("H1: 40 predictions in ONE skill, all in 2026, before the project starts",
         score_files("h1", {"raw/tests.csv": csv_text(one), "ledger.md": ledger(rows)}), "n")

    assigned, results, fixes = [], [], []
    for i in range(30):
        t = s.START + timedelta(weeks=8, days=i)
        a = dict(entry_id=f"a{i}", corrects="", pair_id=f"p{i}", assigned_at=t.isoformat(), topic_1=f"A{i}", topic_2=f"B{i}",
                 coin="heads", tests_written_at=(t - timedelta(hours=1)).isoformat(), test_writer_model="", note="")
        assigned.append(a)
        one, two = g.randint(12, 26), g.randint(12, 26)
        if one < two:
            fixes.append(a | {"entry_id": f"c{i}", "corrects": f"a{i}", "coin": "tails"})
        for topic, m in ((f"A{i}", one), (f"B{i}", two)):         # both studied in one 45-minute block right after the coin flip
            end = t + timedelta(minutes=45)
            results.append(dict(entry_id=f"r{topic}", corrects="", pair_id=f"p{i}", topic=topic, study_minutes="45",
                                study_ended_at=end.isoformat(), tested_at=(end + timedelta(days=7)).isoformat(),
                                correct=str(m), total="30", grader_model="", note=""))
    res = {"raw/h2_results.csv": csv_text(results)}
    before = score_files("h2", res | {"raw/h2_assignments.csv": csv_text(assigned)})
    show("H2: 30 pairs with random marks", before, "mean_gain", "broken")
    show(f"H2: same marks, then {len(fixes)} coin flips 'corrected' after marking",
         score_files("h2", res | {"raw/h2_assignments.csv": csv_text(assigned + fixes)}), "mean_gain", "broken")
    print("      (every fixed-method topic above had one 45-minute session, not three on days 1, 3 and 5: nothing is flagged)")

    a = assigned[0] | {"assigned_at": "2027-03-01T09:00+03:00", "tests_written_at": "2027-03-01T08:00+03:00"}
    pair = [r | {"study_ended_at": e, "tested_at": x} for r, e, x in zip(results[:2],
            ("2027-03-05T23:30+03:00", "2027-03-05T00:30+03:00"), ("2027-03-12T00:30+03:00", "2027-03-12T23:30+03:00"))]
    delays = [(s.when(r["tested_at"]) - s.when(r["study_ended_at"])) / timedelta(days=1) for r in pair]
    print(f"  H2: AI topic tested after {delays[0]:.2f} days, fixed topic after {delays[1]:.2f} days\n      broken={s.h2([a], pair, s.START)['broken']}")

    gap = max(abs(REAL_P(d) - fast_p(d)) for d in ([g.gauss(1.1, 4) for _ in range(40)] for _ in range(10)))
    print(f"  Check of the faster sign-flip test: largest p-value difference over 10 cases {gap:.4f}")


if __name__ == "__main__":
    parts = {"forged": forged, "h1": h1, "h2": h2, "h3": h3, "week50": week50}
    for name in sys.argv[1:] or parts:
        parts[name]()
