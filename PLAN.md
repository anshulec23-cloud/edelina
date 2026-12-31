# PLAN.md: Project Blank Canvas

Version 0.1, draft, last updated 2026-12-31. Not frozen until the owner approves it after critique. No data has been collected.

## 1. Question
Can AI learn how one person works, study the economy, choose a direction and help that person get there, with evidence for each step?

## 2. Rules
- The subject starts as "an engineer". No preset field or country, and past achievements are not used as evidence.
- Legal and practical limits (visa, licence, citizenship, money, time) are gates.
- `raw/` data is never edited by AI. Corrections are added as new entries.
- Every claim has evidence, a confidence level and a disproof condition.
- Agreement between models is not evidence.
- Existing study and work obligations come first.

## 3. Hypotheses
- **H1, the model knows the subject.** Over 40 predictions made before testing, AI mean absolute error is at least 10% lower than that of the section 4 Beta estimate (its mean, a / (a + b)) for the same skill. The estimate uses the same earlier data: only results that existed when the prediction was recorded. AI mean absolute error must also be at least 10% lower than that of repeating the last score in the same skill, taken from the same earlier data. A paired sign-flip test on the 40 differences in absolute error between the AI and the Beta estimate must also give one-sided p < 0.05.
- **H2, the coaching helps.** Over 30 matched topic pairs, AI-chosen study beats a fixed method (self-testing with spaced review) on a 30-item test taken 7 days later. Each pair's difference is the AI-method score minus the fixed-method score, in percentage points. H2 passes only if the mean difference is at least 5 points and a one-sided paired sign-flip test on the 30 differences gives p < 0.025. Ties count as zero and stay in. Simulated power for a true gain of 10 points, ties included: 99% if paired topics are equally hard, 92% if their gap varies with a standard deviation of 10 points, 78% if 15. These figures assume all 30 pairs are finished. A fail means "not shown", not "no effect".
- **H3, the shortage signal is useful.** The test uses United States data only (BLS OEWS national files), so a pass or fail says nothing direct about any other country. It needs one file for every year from 2010 to 2025, which gives 10 test years, 2013 to 2022; other years are not used. H3 is incomplete with fewer than 10 test years. This tests only the shortage signal in `code/backtest.py` (standardised employment growth plus standardised median-wage growth). It does not test V_j, and a pass is not evidence for V_j. The score is the mean excess outcome of the 20 top-ranked occupations, averaged over all test years. H3 passes only if the shortage score is higher than both (a) the momentum score and (b) the 95th percentile of the scores of 10,000 random rankings. To allow for overlapping years, each random ranking shuffles whole score histories among occupations present in the same test years, and uses the same shuffle in every year. The random seed is 0. If H3 fails, the shortage signal is not used. If it passes, it may help shortlist directions but never sets p_j, B_j or C_j. The backtest is not run on real data before this plan is frozen.

## 4. Maths
- Skill: success rate theta ~ Beta(a, b), from Beta(1, 1). Each result is weighted by 0.9^(age in weeks). a adds weighted correct answers, b adds weighted wrong ones.
- Direction j: V_j = p_j * B_j - C_j. B and C are in the same money units over a stated period. Use ranges, run 10,000 draws and count how often each option ranks first.
- p_j is a guess until tests narrow it. Label it as one.

## 5. Stages
| Weeks | Work | Exit condition |
|---|---|---|
| 0 | Critique, fix, freeze | Owner approves |
| 1-4 | Measure the subject | Baseline skills, hours, sleep, retention |
| 5-8 | Map the economy; backtest | Three unlike directions, each with a pass mark |
| 9-20 | Test all three; run H2 (30 pairs, 2 a week, weeks 9-23) | Pick one, or none |
| 21-52 | Build the chosen direction; finish H2 (last tests in week 24) | Monthly review |

## 6. H2 procedure
1. Choose two topics of similar difficulty. A coin flip assigns the method.
2. A separate chat writes both tests, 30 items each, before study starts. It is not told which topic has which method. Neither the subject nor the coach sees the tests.
3. Give both equal study time. The minutes per topic are not set yet; the owner sets them before the freeze.
4. Test 7 days later without AI.
5. A fresh chat grades both topics of a pair together, without knowing the methods.
6. All 30 assigned pairs are analysed. A pair that breaks this procedure counts as its actual difference or zero, whichever is lower. A pair not finished by the end of week 24 counts as -10 points. No mark is shown to the subject until both topics of the pair are graded.

## 7. Stop rules
- A direction that misses its pass mark is dropped.
- H1 fails: do not use the subject model for decisions.
- H2 fails: use the fixed study method.
- Average sleep below 7 hours in a week: reduce workload.

## 8. Success after one year
Outsiders pay for, use or select the subject's work, and prediction error has fallen. One subject cannot show the method works for people in general.

## 9. Files
    PLAN.md
    PLAIN.md         the plan explained for a beginner
    protocol/        frozen versions, change log, open questions, rule flaws, log templates
    human-model/
      CLAUDE.md      rules
      raw/           tests and daily logs
      wiki/          claims with evidence and confidence
      ledger.md      predictions, results, failures
    world/           sources and direction estimates
    code/            backtest.py, scoring.py, rule_checks.py and tests

Keep the repository private. Record the date and model version for every output.

## 10. Roles and prompts

### Builder (Claude Code, Opus 5.6)
> Read PLAN.md. Do not start any stage or collect data. Create the folder structure, log templates and scoring code with tests. List every ambiguity and assumption. Then stop for approval.

### Critic (GPT-6.3 Astra, or another lab's model)
> Try to break PLAN.md. Find confounds, leakage, weak measurements, statistical errors, unsafe steps and prior research that already answers it. Rank problems by severity and give a fix for each. Do not praise.

### Judge (Claude Fable 5.2, or a fresh Opus session)
> You get PLAN.md and the Critic's report. Decide for each criticism: accept or reject, with evidence. Mark what is unresolved. Propose exact text changes. Do not approve the plan yourself.

### Researcher (stage 5-8)
> Map value chains from raw inputs to customers across all fields and countries. Screen broadly, then study the strongest candidates. Cite a source and date for each number, give ranges and state what would change your view.

### Coach (from stage 1)
> Before each test, record your predicted score in the ledger. Never look at a test before the subject has taken it. Teach using only the assigned method. Never edit raw data. Report failures plainly.

Check which models your plans include. If one is unavailable, record the substitute.
