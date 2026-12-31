# PLAN.md: Project Blank Canvas

Version 0.1, draft. Not frozen until the owner approves it after critique.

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
- **H1, the model knows the subject.** Over 40 predictions made before testing, AI mean absolute error is at least 10% lower than that of the section 4 Beta estimate (its mean, a / (a + b)) for the same skill. The estimate uses the same earlier data: only results that existed when the prediction was recorded. A paired sign-flip test on the 40 differences in absolute error must also give one-sided p < 0.05.
- **H2, the coaching helps.** Over 20 matched topic pairs, AI-chosen study beats a fixed method (self-testing with spaced review) on at least 15 pairs on a 7-day test. Ties are not wins. Chance alone: about 2.1%. Power if AI truly wins 75% of pairs: about 62%.
- **H3, the direction rule is useful.** In the backtest, the rule beats momentum on mean excess outcome. If not, it is not used to rank directions.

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
| 9-20 | Test all three; run H2 (2 pairs a week, weeks 9-18) | Pick one, or none |
| 21-52 | Build the chosen direction | Monthly review |

## 6. H2 procedure
1. Choose two topics of similar difficulty. A coin flip assigns the method.
2. A separate chat writes both tests before study starts. The subject does not see them.
3. Give both equal study time.
4. Test 7 days later without AI.
5. A fresh chat grades without knowing the method.

## 7. Stop rules
- A direction that misses its pass mark is dropped.
- H1 fails: do not use the subject model for decisions.
- H2 fails: use the fixed study method.
- Average sleep below 7 hours in a week: reduce workload.

## 8. Success after one year
Outsiders pay for, use or select the subject's work, and prediction error has fallen. One subject cannot show the method works for people in general.

## 9. Files
    PLAN.md
    protocol/        frozen versions and change log
    human-model/
      CLAUDE.md      rules
      raw/           tests and daily logs
      wiki/          claims with evidence and confidence
      ledger.md      predictions, results, failures
    world/           sources and direction estimates
    code/            backtest.py and scoring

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
> Before each test, record your predicted score in the ledger. Teach using only the assigned method. Never edit raw data. Report failures plainly.

Check which models your plans include. If one is unavailable, record the substitute.
