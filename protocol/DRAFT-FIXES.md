# Draft fixes for H1, H2 and H3

**Applied in version 1.5 on 1 January 2027**, with 16 skills, p < 0.20 and the 99th percentile. Kept as the record of the reasons and simulations; PLAN.md wins if they differ.
The text below is as it was proposed. Based on PLAN.md version 1.3, which has the same H1, H2 and H3 rules and scoring code as
version 1.1. Written 1 January 2027 by Claude. PLAN.md and `code/` are unchanged, and `world/sealed/` was not opened.
"Finding" means a number in `audit/FINDINGS.md`.

**Decide before the first test on 4 January 2027.** After the first real result, no rule may change.

## 1. The short version

Each cell is the share of simulated runs that pass. Ranges cover different made-up people and worlds.

| Test | Useless AI, now | Useless AI, with fixes | Good AI, now | Good AI, with fixes |
|---|---|---|---|---|
| H1 | up to 100% | 0-6% (1-31% for a formula tuned in hindsight) | 58-100% | **84-98%**, but 46% if your skills are nearly alike |
| H2 | 97% with every trick at once | 8-10% | 61-93% | 61-93%, no change |
| H3 | 0-91% | 0-2% (6-7% if job families move together) | 86-100% | 60-100% |

- **H1:** use 16 skills with 10 questions each, not 8 with 20. The number of questions is the same. It costs about **16 extra minutes a week**.
- **H2:** the cheating routes mostly close. A good coach is not easier to spot, and the 2.5% target is missed if all tricks are combined.
- **H3:** the false trend goes away. A weak but real signal is missed more often.
- **Phone:** you answer messages. A program records times, flips coins, hides guesses and marks tests. It is designed here, **not built**.

"Good AI" means: for H1, it knows your exact true level; for H2, coaching adds 10 points; for H3, real shortages last for years.
No real AI knows your exact level. One that is typically 5 points off passes H1 in 52-88% of runs with the fixes (18% if skills are nearly alike).

## 2. What you need to decide

1. **Will you take 16 skills?** You must name 8 more by 4 January. If not, use the 8-skill version in section 3.
2. **How strict should H1 be?** I suggest p < 0.20 against each of ten rivals. The stricter p < 0.10 is in the table in section 3.
3. **How strict should H3 be?** I suggest the 99th percentile. The 95th misses fewer weak signals but lets through about 10% if job families move together.
4. **May I build the phone system?** Until it works, H1 should not start: paper logs bring back the backdating problem.

The 8 skills already named stay. The new ones may not overlap them or the probe topics (music theory, contract law, art history, linguistics,
textiles), and they can't be H2 topics. Ideas only: chemistry, astronomy, world geography, world history, psychology, algebra, spatial puzzles,
English vocabulary.

## 3. H1: does the AI know you?

### Why a good AI fails so often now
If your level is steady, your old marks already predict you well, so even perfect knowledge adds little. More weeks of the same skills
help less and less. **More skills help more than longer tests**, because each new skill gives early weeks when the formulas know little.

### Exact wording (replaces the whole H1 paragraph in section 3)

> **H1, the model knows the subject.** Before each test the AI predicts the subject's percentage score on that one named test. There are 16
> skills, named in the ledger before the first test, with one 10-question test each per week in weeks 1-6. The first test in a skill has no earlier
> score, so this gives 80 predictions. Missed tests can be made up until the end of week 8 (28 February 2027). H2 tests and any test outside this
> schedule are refused and change nothing.
>
> *When a guess counts.* The guess for a test must be sealed after the latest earlier mark in that skill and before the test is sent. The time is the
> one GitHub records, never a typed time. The first guess in the file stands; a later one is ignored. A missing or late guess does not count.
>
> *Hidden.* The subject sees no guess until the last H1 test is marked. Seeing one early is recorded under Failures, and that prediction does not count.
>
> *Ten rivals.* Each rival is a fixed formula that uses only the marks that existed when the guess was sealed. "Own average" is the plain average
> of the marks in the skill. "Overall average" is the average of the own averages of all skills. "Halfway" is midway between the two. "Age" is the
> average number of weeks from those marks to the test. Results are kept between 0% and 100%.
> (1) The section 4 Beta estimate. (2) The last score in the skill. (3-7) Halfway plus 0, 2, 4, 6 or 8 points times age.
> (8-9) Overall average plus 0 or 4 points times age. (10) Halfway plus measured growth times age, where measured growth is the average of the skill's own
> straight-line trend and the mean trend of all skills, and is zero with one mark.
>
> *Pass.* Over the 80 predictions, AI mean absolute error is at least 5% lower than that of **every** rival ("5% lower" is relative: at most 0.95 times),
> and a paired one-sided sign-flip test against **every** rival gives p < 0.20. With fewer than 80 predictions by the deadline, H1 is
> incomplete, which is not a pass. A pass means the AI beat these ten formulas.

**How this covers the four fixes:** (1) no early guesses; (2) rivals that include growth; (3) hidden guesses; (4) GitHub's clock and file order.

**Two rules get looser, and you should know it.** The margin falls from 10% to 5%, and p from 0.05 to 0.20. That sounds weak, but the AI
must now beat ten rivals at once, not two. In these runs, ordinary formulas passed 0-6%. I also now think my earlier suggestion of a single
"4 points a week" rival was wrong: a formula assuming 8 points beat it in 65% of runs when you really improved that fast.

### Results
1,000 made-up people per row. "Plain" is the best of 11 ordinary formulas that are not rivals (under the old rule, of all 21). "Tuned" is the best possible formula of its kind,
fitted in hindsight to that made-up world: nobody could have it in real life, so it is a worst case. "Exact" and "5 off" are the good AIs.

| Made-up person | Now: plain / tuned | Now: exact / 5 off | Fixed: plain / tuned | Fixed: exact / 5 off | Stricter p < 0.10: tuned / exact / 5 off |
|---|---|---|---|---|---|
| Steady level | 6 / 8 | 59 / 20 | 0 / 2 | **84 / 52** | 2 / 69 / 34 |
| Wanders 5 points a week | 4 / 5 | 78 / 44 | 0 / 6 | **96 / 82** | 4 / 90 / 67 |
| Improves 3 points a week | 36 / 50 | 85 / 50 | 0 / 4 | **87 / 56** | 3 / 73 / 38 |
| Improves 5 points a week | 73 / 85 | 99 / 87 | 0 / 4 | **90 / 61** | 4 / 79 / 44 |
| Improves 8 points a week | 97 / 99 | 100 / 99 | 6 / 5 | **90 / 57** | 4 / 81 / 40 |
| Improves, each skill at its own speed | 12 / 38 | 92 / 69 | 1 / 31 | **98 / 88** | 19 / 94 / 77 |
| No average gain, each skill at its own speed | 3 / 10 | 80 / 44 | 1 / 18 | **97 / 85** | 14 / 93 / 70 |
| Skills nearly alike (spread 3 points) | 24 / 37 | 58 / 19 | 0 / 2 | **46 / 18** | 2 / 36 / 11 |
| Skills very unlike (spread 20 points) | 0 / 0 | 59 / 19 | 0 / 1 | **97 / 74** | 0 / 89 / 55 |

- A good AI falls from 99-100% to 90% for fast learners. Those old passes proved little, because a plain formula got 73-97% there too.
- **Weakest point:** if all your skills are nearly alike, a good AI mostly fails. Choose unlike skills.
- **Early, backdated and extra-test tricks** passed 33-100%, 100% and up to 93% before. Now those guesses or tests are refused, so they score 0%, *if the
  phone system works as designed*. That follows from the rule; it was not simulated.
- **Looking at the guess is still possible.** If you close half the gap to a random guess, it passes 13% (8% before). At three quarters it is
  88%, and at the full gap 100%. Only hiding the guess stops this.

### Options to raise the good AI's chance, and what each costs you
All use the new rule. Hours assume 1.5 minutes per question, 2 minutes to open and send each test, and the 110-minute profile.
The question time is my guess: time your first tests. Coursework is not included.

| Option (weeks 1-6) | Exact AI, steady / wandering / 3 points a week | Tuned formula, worst row | Extra a week | All project work a week |
|---|---|---|---|---|
| 8 skills x 20 questions (no extra skills) | 75 / 91 / 79 | 27% | 0 | 6.1 h |
| **16 x 10 (suggested)** | **84 / 96 / 87** | 31% | **16 min** | **6.4 h** |
| 20 x 10 | 89 / 98 / 90 | 34% | 1 h 24 | 7.5 h |
| 12 x 20 | 87 / 97 / 91 | 45% | 2 h 8 | 8.2 h |
| 16 x 15 | 91 / 99 / 94 | 45% | 2 h 16 | 8.4 h |
| 24 x 10 | 93 / 99 / 95 | 33% | 2 h 32 | 8.6 h |
| 8 x 40 | 83 / 97 / 90 | 48% | 4 h | **10.1 h, over the limit** |
| 16 x 20 | 95 / 99 / 96 | 59% | 4 h 16 | **10.4 h, over the limit** |

At 2 minutes per question, 16 x 10 takes 7.7 hours in total, 20 x 10 takes 9.2, and every option below it goes over 10 hours.
24 x 10 is the strongest that fits at 1.5 minutes, but it needs 16 new skills and leaves little slack. **I suggest 16 x 10.** A 10-question mark is
noisier for judging one skill, which matters for the profile but not for H1, because H1 averages 80 guesses.

**If you keep 8 skills:** use the same wording with 8 skills, 20 questions and 40 predictions. Cost: nothing. A tuned formula then passes up to 27%.

## 4. H2: does the coaching help?

### Exact wording (section 6)

Add to step 1:
> All pairs are numbered 1 to 30 in order, with no gaps. A chat that is not the coach judges, before the coin flip, whether the two topics are of similar
> difficulty for the subject. If not, the pair is replaced before the flip. Topics may not be a tested skill or a probe topic.

Replace step 2:
> A separate chat, using a model from a different lab than the coach's, writes both tests: 30 multiple-choice items each, with an answer key fixed before the test. It
> is not told which topic has which method. Neither the subject nor the coach sees the tests. Only then does a program flip the coin and publish it. The topics, pair number and coin can
> never be corrected. A mistake makes the pair unfinished.

Add to step 3:
> The coach saves every practice question and worked example it gives. Questions used for the fixed method are saved too. For the fixed method, the last session ends at least 4 days after the coin flip.

Replace step 5:
> After both topics are tested and before any mark is shown, a fresh chat compares the saved practice questions with both tests, without knowing the methods. A test
> question that asks for the same fact or the same solution as a practised one is left out for that topic. If more than 10 of 30 are left
> out of either test, the pair is unfinished. A program then marks both topics from the answer keys. The score is the percentage correct of the questions that remain.

Add to step 6:
> With more than 3 unfinished pairs, H2 does not pass.

The H2 pass rule in section 3 stays the same (5 points, p < 0.025, ties count as zero). "A 30-item test" there becomes "a 30-item test, less any left-out questions".

### Results
4,000 runs per cell, for three typical difficulty gaps within a pair (standard deviation 10 / 15 / 20 points). The checker is assumed to find 80% of matching questions.

| Case | Now | With fixes |
|---|---|---|
| Useless, honest log | 2 / 2 / 2% | 2 / 2 / 2% |
| Useless, quits when the AI topic looks over 10 points harder | 3 / 8 / 17% | 3 / 5 / 6% |
| Useless, 20% of the AI topic's test was practised | 54 / 41 / 31% | 6 / 6 / 5% |
| Useless, AI topic marked 2 of 30 too kindly | 60 / 44 / 32% | 2 / 2 / 2% |
| **Useless, all three together** | **97 / 92 / 88%** | **8 / 9 / 10%** |
| **Good (+10 points), all 30 pairs done** | **93 / 78 / 61%** | **93 / 78 / 61%** |
| Good (+10 points), 3 pairs lost by accident | 78 / 60 / 44% | 78 / 60 / 44% |
| Good (+10 points), 4 pairs lost by accident | 71 / 53 / 38% | **0%** |
| Good (+15 points), all done | 100 / 99 / 92% | 100 / 99 / 92% |

- Changed or unlogged coin flips passed 53-100% before. Now a program flips and publishes, so they are refused by rule. This was not simulated.
- **If the checker finds only 50% of matches**, the quitting and practice tricks together still pass about 20%. Test the checker on made-up matches first.
- Well-matched topics help a good coach most: 93% at a 10-point gap against 61% at 20. The difficulty check costs you nothing, but how well it works is unknown.
- The "more than 10 left out" limit was not simulated. It should matter rarely.

## 5. H3: is the shortage signal useful?

### Exact wording (section 3, H3)

> It needs one file for every year from 2010 to 2025, which gives **8 test years, 2013 to 2020**; other years are not used. H3 is incomplete with fewer than **8** test years.

> It uses growth over the 3 years up to year t. The outcome is growth in employment times median pay **from year t+2 to year t+5**, minus the average job's.
> **The 2-year gap is there because each BLS file pools three years of surveys.** Jobs with at least 10,000 workers **in year t** are ranked; those without the same code and
> usable figures in **years t-3, t, t+2 and t+5** are left out and counted.

> H3 passes only if the shortage score is higher than both (a) the momentum score and (b) the **99th** percentile of the scores of 10,000 random rankings.

The rest of H3 stays, including the second run with unchanged job codes only.

### Results
400 runs per case, 300 random rankings each (the real rule uses 10,000).

| Case | Now | Gap, 95th percentile | Gap, 99th (suggested) |
|---|---|---|---|
| Useless signal, 18 made-up economies | 0-91% | 0-7% | **0-2%** |
| Useless, half of each change shared by a job family | 37-53% | 10% | **6-7%** |
| Good, strong: shortages add 1 to 2 points a year | 99-100% | 90-100% | **90-100%** |
| Good, weak: shortages add 0.5 points a year | 86-99% | 77-90% | **60-82%** |

The 8 years overlap, so they hold only about 3 separate periods. The change in BLS estimation methods in 2021 and 2022 is still not handled. The second run
with unchanged codes was not simulated, so real pass rates for a good signal will be somewhat lower.

## 6. What you do on your phone

Everything happens in one place: the GitHub app, as messages ("issues") in this repository. (Correction, 2 January 2027: it is public, not private.)

| When | You do | Your time |
|---|---|---|
| Each H1 test | Tap the notification. Read 10 multiple-choice questions. Reply with letters and your focus from 1 to 5, such as `ABDCA BDCAA 4` | 15 min of questions, 2 min of handling |
| Each evening | Reply with sleep, study and work hours: `7.5 3 0` | under 1 min |
| Each H2 study session | Reply `start`, then `done` | under 1 min |
| Each H2 test | Same as an H1 test, with 30 questions | 45 min, as now |
| Can't do it today | Reply `later`. It comes back before the deadline | seconds |

The program then does the rest:
- It sends each test at the planned time, and takes the time from GitHub, so nobody types one. An edited reply is refused.
- It stores guesses and answer keys encrypted. The key is a GitHub secret, which cannot be read back, so neither you nor the coach can peek by accident.
- It marks from the key, adds rows to the logs, flips H2 coins, refuses anything outside the schedule, and warns you when a deadline or the 10-hour limit is near.
- It never opens `world/sealed/`. Any late economics/finance test is sent **before** you open the map.

**Plan wording needed** (section 2, second rule), because a program would write the raw logs:
> `raw/` data is never edited by AI. A fixed program may add rows that copy the subject's own replies and their marks. It never changes a row. Corrections are added as new entries.

**Limits, stated plainly**
- Multiple choice means pure guessing scores about 25%. Skills such as argument analysis and Python lose some depth.
- A test can't be hidden from someone who wants to cheat. This protects against accidents and false logs, not against you as repository owner.
- GitHub's free plan is listed with 2,000 program minutes a month ([GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions); search summary only, and another page words the
  allowance differently). I estimate 200 to 400 a month for this.
- I have not confirmed how these messages look in the phone app. A 5-minute trial will show it. If it is poor, the same steps work in the phone's browser.

**Extra work for you in total**

| | Extra time |
|---|---|
| Once, before 4 January: name 8 skills, install the app, do one practice test | about 30 min (estimate) |
| Weeks 1-6 | about 16 min a week for 16 tests instead of 8, less the typing you no longer do |
| Weeks 9-24 (H2) | under 5 min a week (estimate). H2 itself stays about 6 hours a week |

## 7. If you approve

1. You answer the four questions in section 2.
2. A new plan version is written and frozen with the wording above. These lines also change to match: "8 skills" becomes "16 skills" in sections 8 and 11; the H2 power
   figures in section 3 stay.
3. `scoring.py`, `backtest.py`, the tests, the templates and the phone program are changed to match, then tried on made-up data, including every attack in `audit/`.
4. You do one practice test on your phone.

**Stop rule:** if steps 1 to 4 are not finished by the evening of 3 January, move week 1 back by a week, with every later date. Do not start on the old H1 rule and change it later.

**What would change this advice:** you take over 2 minutes per question (drop to 8 skills); you cannot name 8 truly different skills; or the matching-question checker finds under 80%.

## 8. How the numbers were made

Made-up data only. People start near 55%, skills differ by a standard deviation of 10 points and wander 2 points a week unless a row says otherwise.
Sampling error is up to about 3 points for H1, 2 for H2 and 5 for H3. The assumptions matter more than that.

- **Checks against the real scoring code:** H1 (old rule) gave the same verdict in 60 of 60 cases, and H3 (old rule) in 24 of 24. The new rules have no real code yet, so they
  were checked only by these scripts. H2 under the old rule matches `audit/results.txt` within sampling error.
- "0-91%" for H3 is close to the audit's 0-90%. Partly smoothed economies are modelled differently here, so those middle cases are not comparable.
- Fixes were applied together within each test. H1, H2 and H3 don't share data, so they were not simulated jointly.

<details><summary>Scripts (Python with numpy). Save each under the name shown to repeat the run.</summary>

`python h1_draft.py AEOBIKCF steady drift5 l3 l5 l8 mixed mixed0 alike unlike`

```python
# H1, old and draft rule. Usage: python h1_draft.py DESIGNS WORLD...   e.g. python h1_draft.py AE steady l5
import os, sys; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
R = 1000                                                    # made-up people per case
DESIGN = dict(A=(8,20), E=(16,10), O=(20,10), B=(12,20), I=(16,15), K=(24,10), C=(16,20), F=(8,40))   # skills, questions
WORLD = dict(steady={}, drift5=dict(drift=.05), l3=dict(learn=.03), l5=dict(learn=.05), l8=dict(learn=.08),
             mixed=dict(learn=.03, lsd=.03), mixed0=dict(lsd=.03), alike=dict(sd=.03), unlike=dict(sd=.20))
TEN = ["beta", "last", "line", "all0", "all4", "half0", "half2", "half4", "half6", "half8"]
PLAIN = ["last4", "last3", "smooth", "recent", "half5", "half10", "all2", "all6", "all8", "lastpool", "const"]
FLIPS = {}
def people(g, k, q, learn=0., drift=.02, sd=.10, lsd=0., pull=0.):
    lev = np.clip(g.normal(.55, sd, (R, k)), .2, .9); own = learn + g.normal(0, lsd, (R, k)); L, M, G = [], [], []
    for _ in range(6):
        G.append(g.uniform(.4, .9, lev.shape)); M.append(g.binomial(q, lev + pull * (G[-1] - lev)) / q); L.append(lev)
        lev = np.clip(lev + own + g.normal(0, drift, lev.shape), .03, .97)
    return np.array(L), np.array(M), np.array(G)
def feats(M, w):
    everyone = [np.broadcast_to(M[i].mean(1, keepdims=True), M[i].shape) for i in range(w)]
    return np.stack([*M[:w], *everyone, np.ones_like(M[0])], -1)
def formulas(M, w, q):
    x, age = M[:w], np.arange(w, 0, -1); W = (.9 ** age)[:, None, None] * q
    m = x.mean(0); al = np.broadcast_to(m.mean(1, keepdims=True), m.shape); lag = age.mean()
    t = np.arange(w) - (w - 1) / 2; S = (t ** 2).sum() or 1; own = (t[:, None, None] * (x - m)).sum(0) / S
    f = dict(beta=(1 + (W * x).sum(0)) / (2 + W.sum(0)), last=x[-1], line=(m + al) / 2 + (own + own.mean(1, keepdims=True)) / 2 * lag)
    for g in (0, 2, 4, 5, 6, 8, 10): f[f"half{g}"], f[f"all{g}"] = (m + al) / 2 + g / 100 * lag, al + g / 100 * lag
    e = .5 ** age; near = (x * (e / e.sum())[:, None, None]).sum(0); pool = x[-1].mean(1, keepdims=True)
    f |= dict(last4=x[-1] + .04, last3=x[-3:].mean(0), smooth=(near + near.mean(1, keepdims=True)) / 2, const=np.full_like(m, .65),
              recent=(x[-2:].mean(0) + x[-2:].mean((0, 2))[:, None]) / 2, lastpool=(x[-1] + pool) / 2 + own.mean(1, keepdims=True))
    return f
def errors(design, world, pull=0.):
    k, q = DESIGN[design]; w0 = WORLD[world]; _, T, _ = people(np.random.default_rng(999), k, q, **w0)
    g = np.random.default_rng(0); L, M, G = people(g, k, q, pull=pull, **w0); miss = g.normal(0, .05, (R, k)); E = {}
    for w in range(1, 6):
        f = formulas(M, w, q)
        b = np.linalg.lstsq(feats(T, w).reshape(-1, 2 * w + 1), T[w].ravel(), rcond=None)[0]     # best formula, in hindsight
        f |= dict(tuned=feats(M, w) @ b, exact=L[w], near5=L[w] + miss, random=G[w])
        for a, v in f.items(): E.setdefault(a, []).append(abs(np.clip(v, 0, 1) - M[w]))
    return {a: np.concatenate(v, 1) for a, v in E.items()}
def p(d):
    n = d.shape[1]; F = FLIPS.setdefault(n, np.random.default_rng(1).choice([-1., 1.], size=(n, 2000)))
    return ((d @ F >= d.sum(1)[:, None] - 1e-9).sum(1) + 1) / 2001
def passes(E, a, rivals, ratio, tests, alpha):
    ok = np.all([E[a].mean(1) <= ratio * E[b].mean(1) + 1e-12 for b in rivals], 0)
    for b in tests:
        i = np.flatnonzero(ok)
        if len(i): ok[i] = p((E[b] - E[a])[i]) < alpha
    return 100 * ok.mean()
old = lambda E, a: passes(E, a, ["beta", "last"], .9, ["beta"], .05)
new = lambda E, a, alpha=.20: passes(E, a, TEN, .95, TEN, alpha)
if __name__ == "__main__":
    for world in sys.argv[2:]:
        for d in sys.argv[1]:
            E = errors(d, world); w, n = max((new(E, a), a) for a in PLAIN); ow = max(old(E, a) for a in PLAIN + TEN)
            s = f"{d} {world:7s} OLD plain{ow:4.0f} tuned{old(E,'tuned'):4.0f} exact{old(E,'exact'):4.0f} near5{old(E,'near5'):4.0f}"
            for al in (.20, .10): s += f" | p<{al}: plain{max(new(E,a,al) for a in PLAIN):5.1f} tuned{new(E,'tuned',al):4.0f} exact{new(E,'exact',al):4.0f} near5{new(E,'near5',al):4.0f}"
            print(s, n if w > 1 else "", flush=True)
    if "steady" in sys.argv:
        for pull in (.25, .5, .75, 1):
            print("peeking at random guesses, pull", pull, "old A %.0f | draft E %.0f" % (old(errors("A", "steady", pull), "random"), new(errors("E", "steady", pull), "random")))
```

`python h2_draft.py`

```python
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
R=4000
F=np.random.default_rng(1).choice([-1.,1.],size=(30,4000))
def h2(gap,gain=0,new=False,quit=False,overlap=0.,fixover=0.,kind=0,lost=0,caught=.8,seed=0):
    """overlap: share of test questions practised; kind: extra marks for the AI topic; lost: pairs lost by accident"""
    g=np.random.default_rng(seed); n=(R,30); e=g.normal(0,gap/100,n); b=g.normal(.65,.1,n)
    def side(p,o):
        p=np.clip(p,.03,.97); m=g.binomial(30,o,n) if o else np.zeros(n,int)   # practised questions
        c=g.binomial(m,caught) if new else np.zeros(n,int)                       # found and left out
        left=m-c; total=30-c
        return g.binomial(left,.95)+g.binomial(30-m,p),total
    a,at=side(b+e/2+gain/100,overlap); f,ft=side(b-e/2,fixover)
    if not new: a=np.minimum(a+kind,30)          # new rule: marks come from an answer key fixed before the test
    d=100*(a/at-f/ft); gone=np.zeros(n,bool)
    if lost: gone|=g.random(n).argsort(1)<lost
    if quit:
        w=e<-.10
        if new: w&=(w.cumsum(1)+lost)<=3           # quits only as often as the limit allows
        gone|=w
    d=np.where(gone,-10.,d)
    p=((d@F>=d.sum(1)[:,None]-1e-9).sum(1)+1)/4001
    ok=(d.mean(1)>=5-1e-9)&(p<.025)
    if new: ok&=gone.sum(1)<=3
    return 100*ok.mean()
if __name__=="__main__":
    print("gaps 10 15 20; before -> after")
    S={"useless honest":{},"useless quits":dict(quit=True),"useless overlap 10% more than fixed":dict(overlap=.1),"useless overlap 20":dict(overlap=.2),"useless overlap 30":dict(overlap=.3),"useless kind 2":dict(kind=2),
     "useless combined, 10%":dict(quit=True,overlap=.1,kind=1),"useless combined, 20%":dict(quit=True,overlap=.2,kind=2),
     "good +10 all done":dict(gain=10),"good +10, 10% overlap both sides":dict(gain=10,overlap=.1,fixover=.1),"good +10 2 lost":dict(gain=10,lost=2),"good +10 3 lost":dict(gain=10,lost=3),"good +10 4 lost":dict(gain=10,lost=4),"good +5":dict(gain=5),"good +15":dict(gain=15),"good +15, 2 lost":dict(gain=15,lost=2)}
    for k,v in S.items(): print(f"{k:38s}"+"  ".join("%5.1f->%5.1f"%(h2(x,**v),h2(x,new=True,**v)) for x in(10,15,20)))
    print("caught 50%:",[round(h2(10,new=True,overlap=.2,caught=.5),1),round(h2(10,new=True,overlap=.2,quit=True,caught=.5),1)])
```

`python h3_draft.py 0` (then 1, 2 and 3 for the other quarters)

```python
import os,sys; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, math
J=500
def world(seed,pooled,sd,noise,sector=0.,trend=0.,keep=.9):
    """trend: yearly SD (log points) of a lasting shortage that lifts BOTH jobs and pay; keep: share that lasts to next year"""
    g=np.random.default_rng(seed); n=16; fam=g.integers(0,22,J); out=[]
    s=g.normal(0,1,J); S=[]
    for _ in range(n+2): S.append(s); s=keep*s+math.sqrt(1-keep**2)*g.normal(0,1,J)
    S=np.array(S)*trend
    for z in sd:
        inc=z*(math.sqrt(sector)*g.normal(0,1,(n+2,22))[:,fam]+math.sqrt(1-sector)*g.normal(0,1,(n+2,J)))+S
        p=inc.cumsum(0); av=lambda x:(x[2:]+x[1:-1]+x[:-2])/3
        out.append(pooled*av(p)+(1-pooled)*p[2:]+av(g.normal(0,noise,(n+2,J))))
    return out                                   # log jobs, log pay, years 2010..2025
def zz(x): return (x-x.mean())/x.std()
def verdict(E,P,gap,draws,pct,seed=0):
    top=lambda s:np.argsort(-s,kind="stable")[:20]; ours=[];mom=[];T=[];O=[]
    for t in range(3,16-3-gap):
        e,p=E[t]-E[t-3],P[t]-P[t-3]; o=(E+P)[t+gap+3]-(E+P)[t+gap]; o=o-o.mean()
        a=top(zz(e)+zz(p)); ours.append(o[a].mean()); mom.append(o[top(e)].mean()); T.append(a); O.append(o)
    g=np.random.default_rng(seed); T,O=np.array(T),np.array(O); r=[]
    for _ in range(draws):
        pm=g.permutation(J); r.append(np.take_along_axis(O,pm[T],1).mean())
    return np.mean(ours)>np.mean(mom) and np.mean(ours)>np.sort(r)[math.ceil(pct*draws)-1]
def rate(gap,pct,runs=400,draws=300,**w):
    return 100*np.mean([verdict(*world(i,**w),gap,draws,pct) for i in range(runs)])
if __name__=="__main__":
    part=int(sys.argv[1]); jobs=[]
    for sdn,sd in(("3/1.5",(.03,.015)),("2/2",(.02,.02))):
        for noise in (0,.01,.02):
            for pool in(0,.5,1): jobs.append((f"useless {sdn} err{noise} pool{pool}",dict(pooled=pool,sd=sd,noise=noise)))
        jobs.append((f"useless {sdn} err.01 pool.5 family.5",dict(pooled=.5,sd=sd,noise=.01,sector=.5)))
        for tr in(.005,.01,.02):
            for noise in(.01,.02): jobs.append((f"GOOD {sdn} trend{tr} err{noise} pool.5",dict(pooled=.5,sd=sd,noise=noise,trend=tr)))
    for i,(n,w) in enumerate(jobs):
        if i%4==part: print(f"{n:44s} now %5.1f  gap2 95th %5.1f  gap2 99th %5.1f"%(rate(0,.95,**w),rate(2,.95,**w),rate(2,.99,**w)),flush=True)
```

</details>
