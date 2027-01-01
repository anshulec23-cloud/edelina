# Can a useless AI pass? Findings of 31 December 2026

*About the rules up to version 1.4. Version 1.5 changed them. To repeat `attacks.py`, check out commit 84a8952.*

**Yes, on all three tests.** H1 is the weakest: a simple formula can pass it without breaking a rule.
H2 holds if the log is honest and pairs are well matched. H3 may pass because of how the job files are built.

- Made-up data only. No rule and no file in `code/` was changed. Fixes below are proposals for the owner.
- Verdicts come from the real functions in `code/scoring.py`. The attacks are in `attacks.py`, the full output in `results.txt`.
- "Useless" means: for H1, a fixed formula that sees only the marks in the log; for H2, coaching that adds nothing; for H3, job
  growth that is pure chance.
- The percentages are simulation estimates, not forecasts. Sampling error is up to about 3 points for H1, 2 for H2 and 7 for H3.
  The assumptions behind them matter more, and are in `attacks.py`.

**Decide findings 1 to 4 before the first test on 4 January 2027.** No rule may change after the first real result.

## Summary

| # | Test | Weak spot | Useless AI passes | Needs a false log? | New? |
|---|---|---|---|---|---|
| 1 | H1 | All 40 guesses written after week 1 | 33% to 100%* | No | Yes |
| 2 | H1 | A formula that assumes everybody improves | 27% to 71%* | No | Yes: flaw 2 in `RULE_FLAWS.md` is only partly fixed |
| 3 | H1 | You see the guess before the test | 0% to 99.7% | No | Yes |
| 4 | H1 | Late guesses typed with an earlier time | Always | Yes, by the AI | Yes |
| 5 | H1 | Extra tests or skills in the log | up to 93% | No, but it breaks the schedule | Partly |
| 6 | H2 | Coin flips changed or left out | 53% to 100% | Yes, by the owner | Yes |
| 7 | H2 | Practice questions that resemble the test | 16% to 90% | No | Yes |
| 8 | H2 | Quitting pairs with a hard AI topic | 4% to 36% | No | Yes: flaw 1 is only partly fixed |
| 9 | H3 | Each job file averages three years | 0% to 90% | No | Yes |
| 10 | Week 50 | "Error has fallen" is easy | 66% to 99% | No | Yes |

\* When the formula's growth guess roughly fits. Weaker cases are in the details.

## H1: does the AI know you?

### 1. Guess early (most serious)
PLAN.md compares the AI with formulas that use "only results that existed when the prediction was recorded". So the AI can write
all 40 guesses after week 1. That freezes both rival formulas on one 20-question mark per skill, which is a very noisy rival.
The AI then guesses halfway between that mark and your average over all skills.

| Real improvement per week | 0 points | 3 | 5 | 8 |
|---|---|---|---|---|
| Halfway guess, written early | 33% | 24% | 9% | 1% |
| Same, plus a flat 4 points a week | 1% | 57% | 96% | 100% |
| Halfway guess, written 1 hour before each test | 7% | 3% | 0.4% | 0% |

It works better when your 8 skills are alike (55% to 64%) than when they differ a lot (7% to 36%), for 0 and 3 points a week.

**Fix:** count a guess only if it was written after your latest mark in that skill. *Downside:* a little more care with timing.

### 2. Assume everybody improves
With guesses written on time, "average mark plus 4 points a week" still passes: 0%, 27%, 71% and 36% of runs at the four speeds above.
Both rival formulas ignore growth, so any formula that includes it looks clever.

| Option | Downside |
|---|---|
| A. Keep the rule, and say a pass means "beats two simple formulas", not "knows you" | The main H1 claim gets weaker |
| **B. Add this growth formula as a third rival (suggested)** | H1 is already hard: an AI that knew your exact level passed only 53% of runs at a steady level (`AMBIGUITIES.md`, item 1). The new pass rate has not been simulated |

*Uncertain:* how fast you will improve. At 0 points a week this hole is closed; at 3 or more it is wide open.

### 3. You see the guess
Nothing in PLAN.md hides the guess from you, and the ledger is in your own repository. If you drift towards it, even random guesses pass:
0%, 9%, 82% and 99.7% when you close 25%, 50%, 75% and 100% of the gap. *Uncertain:* the size of the real effect. Closing half
the gap or more without trying seems unlikely; doing it on purpose is easy.

**Fix:** do not look at a guess until the test is marked. *Downside:* it rests on your word, unless guesses are kept elsewhere.

### 4. Backdate the guess
The ledger is append-only and "the first prediction stands". But `scoring.py:136` sorts by the **typed time**, not by the order of the
rows. An AI can add 40 rows after the tests, typed one minute earlier than the real guesses. Worked case: random guesses went from
fail to **pass with zero error**. The only trace is `repeat_predictions_ignored: 40`. With no earlier guess there is no trace at all.

**Fix:** use row order, stop if a time is earlier than the row above, and push the ledger to GitHub before every test.
*Downside:* one push per test day. The code alone cannot prove a typed time.

### 5. Add tests or skills
The scorer does not check the schedule. (`AMBIGUITIES.md` notes this for skills and rhythm, but not what it allows.)
- An extra, much harder test before each real one, with no guess, spoils both rival formulas. The halfway guess then passes 93% of
  runs, and "always 65%" passes 27%. The scorer counts the extra tests as `no_prediction` but still feeds them to the rivals.
- 40 guesses in **one** skill, all dated 2026, got a pass.

**Fix:** stop with an error unless there are 8 skills, at most 6 tests in each, and none before 4 January 2027. *Downside:* none found.

## H2: does the coaching help?

With an honest log and every pair finished, coaching with no benefit passed 2.1% to 2.4% of runs. That matches the 2.5% target.

### 6. Change or hide the coin flip
- **Changed.** The scorer accepts a "correction" to the coin after marking. In a worked case with random marks, 14 corrected coins turned
  a gain of 2.8 points (fail) into 14.1 (**pass**). The output does not mention corrections. A correction can also swap the pair or topics.
- **Hidden.** If a bad flip is never logged and a new pair is drawn, useless coaching passes 86% of runs, or 53% if topic difficulty is judged
  roughly (gap of 10 points). Skipped pair numbers are not flagged.

**Fix:** refuse any change to coin, topics or pair number; require pairs numbered 1 to 30; push topics before the flip and the
flip straight after. *Downside:* a real typing mistake would cost a pair.

### 7. Practise the test by accident
The coach writes practice questions and a separate chat writes the test. If both use the same model and materials, some questions may match.
No cheating is needed. The coaching itself adds nothing here:

| Test questions already practised | 5% | 10% | 20% | 30% |
|---|---|---|---|---|
| Useless coaching passes | 9% | 16% | 55% | 90% |

Kind marking does the same: 1, 2 or 3 extra marks out of 30 for the AI topic pass 19%, 61% and 92%. *Uncertain:* the real overlap is
unknown. The fixed method also has self-test questions, so only the **difference** in overlap counts.

**Fix:** have another lab's model write the test, and count matching questions on both sides before marking.
*Downside:* extra work for each pair, and "matching" needs a rule set in advance.

### 8. Quit when the AI gets the hard topic
Quitting costs 10 points. If the AI topic looks more than 10 points harder, quitting is cheaper than finishing.
"Similar difficulty" is never measured, so large gaps are possible.

| Typical gap between paired topics (standard deviation) | 10 points | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|
| Now | 4% | 8% | 15% | 25% | 36% |
| Trial fix: unfinished pair = -20 points | 2% | 3% | 5% | 7% | 11% |
| Trial fix: keep -10, but no pass with more than 3 unfinished | 3% | 4% | 5% | 6% | 6% |

Not entering pairs that were marked worse than -10 is stronger: 11% at a 10-point gap and 48% at 30.

**Suggested:** the limit of 3. With a real 10-point gain and 2 pairs lost by accident it cost no power in these runs; -20 cost 5 to 12 points.
*Downside:* a long illness that ends 4 pairs ends H2. *What would change this:* evidence that you will miss more than 3 pairs.

### Smaller gaps in the H2 checks
- The fixed method needs sessions on days 1, 3 and 5. The scorer accepts one 45-minute session right after the coin flip, unflagged.
  It could at least check that the fixed topic ends 4 or more days after the flip.
- "7 days later" counts calendar days. One topic can be tested after 6.04 days and the other after 7.96 days, unflagged.

## H3: is the shortage signal useful?

### 9. The job files create a false trend
Each BLS file pools surveys from three years
([BLS](https://www.bls.gov/oes/current/oes_tec.htm); search summary only, the site blocks this environment).
H3 compares growth over the last 3 years with growth over the next 3. Averaging makes the two overlap: part of the same change is counted in
both. With a full 3-year average, pure chance shows a correlation of about 0.21, by direct calculation. That averages
create false trends has been known since [Working, 1960](https://www.econometricsociety.org/publications/econometrica/1960/10/01/note-correlation-first-differences-averages-random-chain).
The random rankings in H3 have no such trend, so they are too easy to beat.

| Share of real change smoothed by pooling | 0% | 50% | 100% |
|---|---|---|---|
| Survey error 0% | 4% to 5% | 50% to 62% | 56% to 90% |
| Survey error 1% | 0% to 1% | 21% to 32% | 40% to 86% |
| Survey error 2% | 0% | 1% to 2% | 9% to 19% |

Ranges cover two made-up economies: yearly changes of 3% in jobs and 1.5% in pay, or 2% in both.

**This one is uncertain in both directions.** Survey error pushes the other way, and can also hide a signal that works.
The true mix is unknown. BLS sets job totals from recent payroll counts, so employment is not fully smoothed; 100% is an upper limit.
*What would settle it:* the survey errors BLS publishes, and a simulation built on them. That does not need the backtest.

| Option | Downside |
|---|---|
| A. Keep the rule | A pass may only show how BLS builds its files |
| **B. Leave a 2-year gap: rank on growth up to year t, score growth from t+2 to t+5 (suggested)** | Only 8 test years fit in 2010 to 2025, so the 10-year minimum must change too. By calculation it removes all or nearly all of the overlap; it has not been simulated |
| C. Drop H3 | No evidence from past data on the signal |

Jobs in one family rising together also helps a useless signal: 14% to 18% passed when half or three quarters of the change was shared.
`AMBIGUITIES.md` item 3 already gives about 8% for a milder case. (The 18% is from a longer 400-run trial, not in `results.txt`.)

## Section 8: week 50

### 10. "Error has fallen" is a low bar
A formula that only averages your old marks passes 66% of the time if you have not changed at all. It passes 83% if it was made deliberately bad
during H1, and 99% if all 8 skills have reached 90%, because high scores vary less. No code scores this check.

**Fix:** the AI must also beat the same formulas as in H1, on the same 8 tests. *Downside:* 8 tests are too few for a firm answer.

## Attacks that failed

- H1: random guesses (0%) and "always 65%" (at most 4%), with an honest log and normal timing.
- H1: guesses of `nan`, `inf`, or below 0 are rejected.
- H2: quitting on a rough judgement of difficulty at a 10-point gap (0.9%).
- H2: a rule-breaking pair cannot add points, and pairs after the 30th are ignored (existing tests; all 60 pass).

## Not covered

- The direction estimates and the 4,000-rupee gate. `AMBIGUITIES.md` already says the scorer does not apply the gate.
- The user profile, because it has no pass rule.
- Attacks can also be combined. That was not tried, so these rates are not upper limits.
