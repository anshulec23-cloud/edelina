"""How often did the pass rules of PLAN.md versions 0.1 to 1.4 give the wrong answer? Made-up data only.

Kept as a record: the H1 and H2 parts use the old numbers written below. Version 1.5 is in protocol/DRAFT-FIXES.md. The h3 part
runs the scorer as it is now, so it no longer repeats the old H3 figures.

Needs numpy (the scorer itself does not). Run: python code/rule_checks.py
For H3, which takes about half a minute: python code/rule_checks.py h3
The figures are quoted in protocol/RULE_FLAWS.md. They depend on the assumptions written here.
"""
import math, os, random, sys
from multiprocessing import Pool

import numpy as np

import scoring as s

RUNS = 5000
H1_N, H1_MAX_RATIO, H1_ALPHA = 40, 0.9, 0.05      # versions 0.1 to 1.4
rng = np.random.default_rng(0)
FLIPS = rng.choice([-1.0, 1.0], size=(4000, H1_N))


def p_values(d):
    """One-sided sign-flip p for each row of d, with fewer flips than the scorer uses."""
    flipped = d @ FLIPS[:, :d.shape[1]].T
    return ((flipped >= d.sum(1)[:, None] - 1e-9).sum(1) + 1) / (len(FLIPS) + 1)


def h2(gain, gap, quit_when="never", unfinished=s.H2_UNFINISHED):
    """Share of runs that pass H2.

    Scores average 65%, topics vary by 10 points, and the two topics of a pair differ in
    difficulty by a standard deviation of `gap` points. `unfinished` is what a quit pair scores.
    """
    n = (RUNS, s.H2_PAIRS)
    base, g = rng.normal(0.65, 0.10, n), rng.normal(0, gap / 100, n)
    ai, fixed = (rng.binomial(s.H2_ITEMS, np.clip(base + k * (g / 2 + gain / 200), 0.02, 0.98))
                 / s.H2_ITEMS * 100 for k in (1, -1))
    quit_pair = {"never": np.zeros(n, bool),
                 "poor first mark": ai < 65,           # AI topic tested first, mark seen, then quits
                 "AI got harder topic": g < 0,         # quits after seeing the coin flip
                 "2 at random": rng.random(n) < 2 / s.H2_PAIRS}[quit_when]
    d = np.where(quit_pair, unfinished, ai - fixed)
    return ((d.mean(1) >= s.H2_MIN_GAIN - 1e-9) & (p_values(d) < s.H2_ALPHA)).mean()


def h1(learning, test_spread=0.0, drift=0.02, skills=8, weeks=6, items=20):
    """Share of runs that pass H1 (old rule, then current rule, which adds the last score).

    One test per skill per week. The level rises by `learning` a week, plus random drift, and
    `test_spread` is how much single tests vary in difficulty.
    """
    level = np.clip(rng.normal(0.55, 0.10, (RUNS, skills)), 0.2, 0.9)
    true, mark, ease = [], [], []
    for _ in range(weeks):
        ease.append(rng.normal(0, test_spread, level.shape))
        true.append(np.clip(level + ease[-1], 0.03, 0.97))
        mark.append(rng.binomial(items, true[-1]) / items)
        level = np.clip(level + learning + rng.normal(0, drift, level.shape), 0.03, 0.97)
    mark, errors = np.array(mark), {}
    for w in range(1, weeks):
        weight = s.DECAY ** np.arange(w, 0, -1)[:, None, None] * items
        beta = (1 + (weight * mark[:w]).sum(0)) / (2 + weight.sum(0))
        guesses = {"beta": beta, "last score": mark[w - 1], "mean of last two": mark[max(0, w - 2):w].mean(0),
                   "knows true level": true[w], "knows only test difficulty": np.clip(beta + ease[w], 0, 1)}
        for name, g in guesses.items():
            errors.setdefault(name, []).append(abs(g - mark[w]))
    errors = {k: np.concatenate(v, 1)[:, :H1_N] for k, v in errors.items()}

    def beats(a, b):
        return (a.mean(1) <= H1_MAX_RATIO * b.mean(1) + 1e-12) & (p_values(b - a) < H1_ALPHA)

    out = {}
    for name in list(errors)[1:]:
        old = beats(errors[name], errors["beta"])
        current = old & (errors[name].mean(1) <= H1_MAX_RATIO * errors["last score"].mean(1) + 1e-12)
        out[name] = (old.mean(), current.mean())
    return out


def h3_world(args, jobs=500):
    """Does a useless signal pass H3 (all jobs only, then the current rule)?

    Employment and pay move at random, so past growth says nothing about the future. A `share` of
    jobs is redefined but keeps its code. That shifts its figures by a typical `size` (log points;
    half that for pay), phased in over 2019 to 2021 because each file pools three years of surveys.
    """
    seed, share, size = args
    g, data, redefined = random.Random(seed), {y: {} for y in s.backtest.DATA_YEARS}, set()
    for c in map(str, range(jobs)):
        emp = pay = math.log(50_000)
        shift = (0, 0)
        if g.random() < share:
            redefined.add(c)
            shift = g.gauss(0, size), g.gauss(0, size / 2)
        for y in data:
            emp, pay = emp + g.gauss(0, 0.03), pay + g.gauss(0, 0.015)
            phase = min(max((y - 2018) / 3, 0), 1)
            data[y][c] = math.exp(emp + phase * shift[0]), math.exp(pay + phase * shift[1])
    out = s.h3(data, set(data[2010]) - redefined, draws=200)
    return out["all_jobs"]["verdict"] == "pass", out["verdict"] == "pass"


def h3(runs=200):
    print("H3, share of runs in which a useless signal passes: all jobs only, then current rule")
    with Pool(max(1, min(4, (os.cpu_count() or 2) - 1))) as pool:
        for share, size in ((0, 0), (0.05, 0.1), (0.05, 0.2), (0.05, 0.4)):
            old, current = zip(*pool.map(h3_world, [(i, share, size) for i in range(runs)]))
            print(f"  {share:.0%} of jobs redefined, typical shift {size:.0%}:",
                  f"{sum(old) / runs:.1%} {sum(current) / runs:.1%}")


if __name__ == "__main__":
    if sys.argv[1:] == ["h3"]:
        sys.exit(h3())
    print("H2, share of runs that pass. Topic gap has SD 0, 10, 15 points")
    print("  real gain of 10 points:", *(f"{h2(10, g):.0%}" for g in (0, 10, 15)))
    for score in (0, s.H2_UNFINISHED):   # old rule, then current rule
        print(f" an unfinished pair scores {score}:")
        for q in ("never", "poor first mark", "AI got harder topic"):
            print(f"  no real gain, quits: {q}:", *(f"{h2(0, g, q, score):.1%}" for g in (0, 10, 15)))
        print("  real gain of 10, 2 pairs lost at random:",
              *(f"{h2(10, g, '2 at random', score):.0%}" for g in (0, 10, 15)))
    print("H1, share of runs that pass: old rule, then current rule (last score must also be beaten)")
    for learning, spread in ((0, 0), (0.03, 0), (0.05, 0), (0.08, 0), (0, 0.05), (0, 0.10)):
        print(f" learns {learning * 100:.0f} points a week, test difficulty SD {spread * 100:.0f} points")
        for name, (old, current) in h1(learning, spread).items():
            print(f"  {name}: {old:.1%} {current:.1%}")
