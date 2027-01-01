# Flaws in the pass rules: decided

*A record of the rules up to version 1.4. Version 1.5 replaced several of them: see `DRAFT-FIXES.md`.*

Flaws 1 to 3 were found in the audit of 2026-12-31. **The owner approved option B for all three the same day, and all are applied**
in PLAN.md and `code/scoring.py`. "Before" below means the old rule. The figures come from
`python code/rule_checks.py`: 5,000 runs of made-up data each, under the assumptions written in that file.
They are estimates, not measurements of the owner.

## 1. H2 can pass with no real benefit if pairs are abandoned (most serious)

**Problem.** An unfinished pair counts as zero. A pair heading for a bad result can be quietly dropped,
so it scores 0 instead of, say, -20. This does not need dishonesty; giving up on the pairs that feel
bad is enough.

How often H2 passes when the coaching has **no** benefit (the rule aims for at most 2.5%), with paired
topics differing in difficulty by a standard deviation of 10 points:

| Behaviour | Before: unfinished = 0 | Option B: unfinished = -10 |
|---|---|---|
| Finishes every pair | 2.3% | 2.2% |
| Quits when the first mark is poor | 21% | 0.2% |
| Quits when the coin gives AI the harder topic | 29% | 0.2% |

| Option | Downside |
|---|---|
| A. Keep the rule | A pass means little if several pairs are unfinished. |
| **B. Unfinished = -10 points, and show no mark until both topics of a pair are graded (chosen)** | Honest illness costs power: with a real 10-point gain and 2 pairs lost at random, the pass rate is 81%, against 90% before. |
| C. No pass if more than 3 pairs are unfinished | Simple, but a month of illness ends the test. |

*Uncertain:* how many pairs you will miss. More than about 4 would make B too harsh.

**Text for B, section 6 step 6, last sentence:** "A pair not finished by the end of week 24 counts as
-10 points. No mark is shown to the subject until both topics of the pair are graded."

## 2. H1 can pass without knowing you, if you improve quickly

**Problem.** The Beta formula averages old results, so it lags behind a fast learner. Repeating your
last score then beats it, with no understanding of you.

| Your improvement per week | "Repeat the last score" passed before | "Mean of last two" passed before | Same, with option B |
|---|---|---|---|
| 0 points | 0% | 0.1% | 0%, 0.1% |
| 3 points | 2% | 8% | 0%, 2% |
| 5 points | 30% | 58% | 0%, 6% |
| 8 points | 97% | 99.5% | 0%, 0.3% |

| Option | Downside |
|---|---|
| A. Keep the rule | A pass may only show that you improved. |
| **B. Also require AI error at least 10% lower than repeating the last score (chosen)** | Slightly harder rule. An AI that knew your exact level lost under 1 point of pass rate in these runs. |
| C. Make the formula forget faster | Needs a new decay number with no evidence for it. |

*Uncertain:* how fast you will improve. If under 3 points a week, the flaw hardly matters.

**Text for B, section 3 H1, added sentence:** "AI mean absolute error must also be at least 10% lower than
that of repeating the last score in the same skill, taken from the same earlier data."

A related leak is already closed as a procedure fix, not a rule change: an AI that saw how hard each test
was, but knew nothing else, passed 23% to 62% of runs. The coach may no longer see tests in advance.

## 3. H3 can pass on a single test year

**Problem.** The plan sets no minimum. One three-year period can be a fluke of the time, such as 2020, and
the random-ranking check cannot see that because it only shuffles occupations within that period.

| Option | Downside |
|---|---|
| A. Keep the rule | One unusual period can decide it. |
| **B. Require at least 10 test years, else "incomplete" (chosen)** | Needs 16 consecutive yearly files, set by the owner as 2010 to 2025. Overlap means 10 test years hold only about 4 separate three-year periods. |
| C. Require 3 non-overlapping test years | Cleaner, but very few data points. |

*Uncertain:* 10 is a judgement, not a calculated number. What would change it: finding fewer than 16 comparable files.

**Text for B, section 3 H3, added sentence:** "H3 is incomplete with fewer than 10 test years."

## 4. H3 can pass because job definitions changed

Found by the critique of version 0.1 and approved for fixing the same day.

**Problem.** BLS moved to new job definitions over 2019 to 2021
([BLS](https://www.bls.gov/oes/soc_2018.htm), read as a search summary). A job that kept its code but changed its content can
show false growth in two periods running, which looks like a signal that works. `python code/rule_checks.py h3`, 200 runs each:

| Made-up case | Useless signal passed before | Now |
|---|---|---|
| No jobs redefined | 3.5% | 3.5% |
| 5% of jobs, typical shift 10% | 7% | 4% |
| 5% of jobs, typical shift 20% | 18% | 4.5% |
| 5% of jobs, typical shift 40% | 50% | 5% |

**Fix.** H3 must also pass with only the jobs the BLS crosswalk maps one-to-one to the same code.

*Uncertain:* the share of jobs and the shift sizes are assumptions. The table also assumes the crosswalk flags every redefined job;
it does not, so the real protection is weaker. The estimation method also changed in 2021 and 2022, which this does not address.

## Stop rule for this list

After the first real result, none of these may change.
