# PLAN.md: Project Blank Canvas

Version 1.4, frozen on 2027-01-01 at the owner's instruction. It replaces version 1.3 and fixes how the profile probes are studied, tested and rated (section 11); H1, H2, H3 and their pass rules are unchanged. No data had been collected.

## 1. Question
Can AI learn how one person works, study the economy, choose a direction and help that person get there, with evidence for each step?

## 2. Rules
- The subject starts as "an engineer". No preset field or country, and past achievements are not used as evidence.
- Legal and practical limits (visa, licence, citizenship, money, time) are gates.
- `raw/` data is never edited by AI. Corrections are added as new entries.
- Every claim has evidence, a confidence level and a disproof condition.
- Agreement between models is not evidence.
- Existing study and work obligations come first.
- No rule changes after the first real result.

## 3. Hypotheses
- **H1, the model knows the subject.** Before each test the AI predicts the subject's percentage score on that one named test. There are 8 skills, with one 20-question test each per week in weeks 1-6. The first test in a skill has no earlier score, so this gives 40 predictions. Missed tests can be made up until the end of week 8 (28 February 2027). H2 tests do not count. Over the 40 predictions, AI mean absolute error is at least 10% lower than that of the section 4 Beta estimate (its mean, a / (a + b)) for the same skill. The estimate uses the same earlier data: only results that existed when the prediction was recorded. AI mean absolute error must also be at least 10% lower than that of repeating the last score in the same skill, taken from the same earlier data. A paired sign-flip test on the 40 differences in absolute error between the AI and the Beta estimate must also give one-sided p < 0.05. "10% lower" is relative: AI error is at most 0.9 times the baseline's error. With fewer than 40 predictions by the deadline, H1 is incomplete, which is not a pass.
- **H2, the coaching helps.** Over 30 matched topic pairs, AI-chosen study beats a fixed method (self-testing with spaced review) on a 30-item test taken 7 days later. Each pair's difference is the AI-method score minus the fixed-method score, in percentage points. H2 passes only if the mean difference is at least 5 points and a one-sided paired sign-flip test on the 30 differences gives p < 0.025. Ties count as zero and stay in. Simulated power for a true gain of 10 points, ties included: 99% if paired topics are equally hard, 92% if their gap varies with a standard deviation of 10 points, 78% if 15. These figures assume all 30 pairs are finished. A fail means "not shown", not "no effect".
- **H3, the shortage signal is useful.** The test uses United States data only (BLS OEWS national files), so a pass or fail says nothing direct about any other country. It needs one file for every year from 2010 to 2025, which gives 10 test years, 2013 to 2022; other years are not used. H3 is incomplete with fewer than 10 test years. This tests only the shortage signal in `code/backtest.py` (standardised employment growth plus standardised median-wage growth). It does not test V_j, and a pass is not evidence for V_j. The signal measures growth, so a pass does not show a shortage of workers. It uses growth over the previous 3 years. The outcome is growth in employment times median pay over the next 3 years, minus the average job's. Jobs with at least 10,000 workers are ranked; those without the same code and usable figures in all three years are left out and counted. The score is the mean excess outcome of the 20 top-ranked occupations, averaged over all test years. H3 passes only if the shortage score is higher than both (a) the momentum score and (b) the 95th percentile of the scores of 10,000 random rankings. To allow for overlapping years, each random ranking shuffles whole score histories among occupations present in the same test years, and uses the same shuffle in every year. The random seed is 0. H3 must pass both (a) and (b) twice: once with all jobs, and once with only the jobs that the official BLS list (2010 SOC to 2018 SOC) maps one-to-one to the same code, so not split, merged or recoded. If H3 fails, the shortage signal is not used. If it passes, it may help shortlist directions but never sets p_j, B_j or C_j. The backtest is not run on real data before this plan is frozen.

## 4. Maths
- Skill: success rate theta ~ Beta(a, b), from Beta(1, 1). Each result is weighted by 0.9^(age in weeks). a adds weighted correct answers, b adds weighted wrong ones.
- Direction j: V_j = p_j * B_j - C_j. B and C are in the same money units over a stated period. Use ranges, run 10,000 draws and count how often each option ranks first.
- "Carry on as now" is always an option and scores zero. B and C are measured against it.
- Loss gate: the most the owner can lose, beyond the Claude subscription, is 4,000 Indian rupees in total for the whole project. A direction whose worst-case loss is above what is left of that is out, whatever its V_j.
- p_j is a guess until tests narrow it. Label it as one.

## 5. Stages
Week 1 starts on Monday 4 January 2027. All project work together is at most 10 hours a week. No break is planned.

| Weeks | Work | Exit condition |
|---|---|---|
| 0 | Critique, fix, freeze. AI agents may start the sealed world map (section 12) | Owner approves |
| 1-6 | Measure the subject: H1 tests and user profile (section 11) | Baseline skills, hours and sleep; profile report |
| 7-8 | Only after the profile report: open the sealed map, check and update it, backtest, choose directions. Finish H1 (make-up tests until week 8) | Three unlike directions, each with a pass mark |
| 9-20 | Test all three; run H2 (30 pairs, 2 a week, weeks 9-23) | Pick one, or none |
| 21-52 | Build the chosen direction; finish H2 (last tests in week 24) | Monthly review |

## 6. H2 procedure
1. Choose two topics of similar difficulty that share no content. No topic is used twice.
2. A separate chat writes both tests, 30 items each. It is not told which topic has which method. Neither the subject nor the coach sees the tests. Only then does a coin flip assign the method.
3. Study each topic for 45 minutes in total, with the same materials and tools for both.
   - Fixed method: three 15-minute sessions on days 1, 3 and 5. Read and self-test first, then self-test only. Test on day 12.
   - AI method: the coach may change the order, explanations, practice questions and timing, nothing else. It writes its plan in the ledger before study starts.
4. Test without AI 7 days after the last study session on that topic.
5. A fresh chat grades both topics of a pair together, without knowing the methods.
6. All 30 assigned pairs are analysed. A pair that breaks this procedure counts as its actual difference or zero, whichever is lower. A pair not finished by the end of week 24 (20 June 2027) counts as -10 points. This is the main analysis and alone decides H2. The average of finished pairs is also reported, but cannot change the verdict. No mark is shown to the subject until both topics of the pair are graded.

## 7. Stop rules
- A direction that misses its pass mark is dropped.
- H1 fails: do not use the subject model for decisions.
- H2 fails: use the fixed study method.
- Average sleep below 7 hours in a week: reduce workload.
- When time is short, cut direction work first, then H2.
- The subject can stop at any time, for any reason.

## 8. Success after one year
- Outsiders pay for, use or select the subject's work. Each direction's pass mark names an outside event, a number and a date.
- Prediction error has fallen: in week 50 each of the 8 skills gets one new 20-question test, and the AI's mean absolute error on these is lower than its H1 average.

Passing H1, H2 and H3 does not answer the whole question in section 1. One subject cannot show the method works for people in general.

## 9. Files
    PLAN.md
    PLAIN.md         the plan explained for a beginner
    protocol/        frozen versions, change log, open questions, rule flaws, log templates, evidence review, niche research rules
    human-model/
      CLAUDE.md      rules
      raw/           tests and daily logs
      wiki/          claims with evidence and confidence, including the profile report
      ledger.md      predictions, study plans, results, failures
    world/           sources and direction estimates
      sealed/        world map, closed until the owner has checked the profile report (section 12)
    code/            backtest.py, scoring.py, user_profile.py, rule_checks.py, niches.py and tests

Keep the repository private. Record the date and model version for every output.

## 10. Roles and prompts

### Builder (Claude Code, Opus 5.6)
> Read PLAN.md. Do not start any stage or collect data. Create the folder structure, log templates and scoring code with tests. List every ambiguity and assumption. Then stop for approval.

### Critic (GPT-6.3 Astra, or another lab's model)
> Try to break PLAN.md. Find confounds, leakage, weak measurements, statistical errors, unsafe steps and prior research that already answers it. Rank problems by severity and give a fix for each. Do not praise.

### Judge (Claude Fable 5.2, or a fresh Opus session)
> You get PLAN.md and the Critic's report. Decide for each criticism: accept or reject, with evidence. Mark what is unresolved. Propose exact text changes. Do not approve the plan yourself.

### Map makers and challenger (any time, sealed)
> Follow section 12. Describe each industry from cited sources, with dates and ranges. A separate agent challenges the entries and the top-ranked niches. Score only by the rules committed before the search. No career or investment advice and nothing about the subject. Write only in `world/sealed/` and report only progress.

### Researcher (weeks 7-8, only after the profile report)
> Start from the sealed map and update it. Map value chains from raw inputs to customers across all fields and countries. Screen broadly, then study the strongest candidates. Cite a source and date for each number, give ranges and state what would change your view.

### Coach (from stage 1)
> Before each test, record your predicted score in the ledger. Never look at a test before the subject has taken it. Teach using only the assigned method. Never edit raw data. Report failures plainly.

Check which models your plans include. If one is unavailable, record the substitute.

## 11. User profile (weeks 1-6, exploratory)
It describes how the subject works. It has no pass rule and changes nothing in H1, H2 or H3.

| What | How it is measured |
|---|---|
| Interest | One free-choice hour a week: any activity, useful or not. Log the choice, the other options, enjoyment (1-5) and whether the subject wanted to continue |
| Focus, peak hours | Rate focus 1-5 straight after each skill test and free hour, with its start time. In a probe, rate it after the second test and before the hard problem. Peak hours use tests and probes only |
| Learning speed | Points gained between a test before and a test after 20 minutes of study on a probe topic |
| 7-day retention | Change in points on a new test exactly 7 days later |
| Persistence | Minutes spent on a hard problem before stopping (at most 10), and planned sessions missed |

**Probes.** One in each of weeks 1-5, with retests in weeks 2-6. Each takes 40 minutes: test (5), study (20), test (5), hard problem (10). The retest takes 5. The owner lists five unfamiliar, unlike topics in the ledger before the first probe. A probe topic cannot be repeated, reused in H2, or overlap the 8 tested skills. A separate chat writes the tests and the hard problem for each topic. No answers or marks are shown until after the retest. Probes rotate between morning, afternoon and evening.

**Probe study.** The same for all five topics: 20 minutes reading one short written text, then recalling it from memory and checking against the text. The five texts are about the same length. A chat that has not seen the questions writes the text, and the subject first sees it when study starts. No other material and no AI help during study.

**Probe tests.** The test-writing chat gets the finished text and writes 30 questions on it as one pool, all of one question type, which is recorded in the ledger before the probe. It replaces questions that answer each other, then splits the pool into three 10-question tests by a random draw, not by choice.

**Time.** Added time stays under 2 hours a week, inside the 10-hour limit: free hour 60 minutes, probe 40, retest 5, logging 5, so 110 at most. In week 6 there is no probe, and checking the report takes at most 30. H1 tests are not moved or changed for the profile. When time is short in weeks 1-6, cut the profile before the H1 tests.

**Report.** By the end of week 6 (14 February 2027) a chat that made no H1 predictions writes `human-model/wiki/profile-week-6.md` from the template. Each claim gives its evidence, confidence, another possible explanation and what would disprove it. Confidence is medium only with at least 5 observations (5 in each group, if groups are compared) and the same pattern in weeks 1-3 and 4-6; otherwise it is low. High is not used. Missing data is reported as "not enough data".

**Use.** Market research, the backtest and direction choice start only after the owner has checked the report. The one exception is the sealed map in section 12. If it is late, they wait; H1 and H2 dates do not move. The profile may suggest directions to look at. It never sets p_j, B_j, C_j, a pass mark or a gate. The AI that makes H1 predictions does not see profile logs or the report until H1 is finished. If H1 fails, section 7 still applies: AI does not use the profile for decisions, though the owner may read it.

## 12. Sealed world map
AI agents may map the world's industries and niches before the profile report, so that weeks 7-8 start with checked material. It changes nothing in H1, H2 or H3.

**Seal.** The map stays in `world/sealed/`. Until the owner has checked the profile report, only the agents that make or challenge the map may open it. The owner, the coach, the AI that makes H1 predictions, the chats that write or grade tests and the chat that writes the profile report may not. Those agents tell the owner only about progress, never about findings. The owner records the date of opening in the ledger. If someone sees part of the map early, that is recorded in the ledger under Failures, and the profile report names it as another possible explanation.

**Background entries.** 28 entries cover the whole economy in the order of the United Nations industry classification (ISIC): money flow, investment, bottlenecks, shortages, entry barriers and emerging technology. They are not ranked. A separate agent challenges each one, and both the challenge and the answer are kept.

**Niches.** This replaces the target of 20 industries and the ban on rankings.
1. Scan at least 100 niches across all fields. At least a third are little discussed and not mainly about AI.
2. Study the 30 with the highest scores: value chain, money, bottlenecks, who profits, entry barriers.
3. A separate agent tries to destroy the case for each of the top 10. Each then gets a measurable 12-month and 24-month prediction, with what would disprove it.

**Scores.** Seven measures, 0-5: growth in investment, hiring, research and patents; falling costs; bottleneck severity; talent scarcity. The bands and all other rules are in `protocol/world-research/RULES.md`, committed before the search. Missing means unknown, not zero. Rankings are tested under 10,000 random weightings. A high score means fast change and tight supply, not a good choice.

**No advice.** The map holds no career or investment advice, nothing about the subject, and no p_j, B_j, C_j or V_j. The ranking never sets any of these and does not choose or rule out a direction. The agents are told nothing about the subject.

**Evidence.** Each figure has a source, a date and a range. Claims read only as search summaries are marked. Work is saved after each batch, and `world/PROGRESS.md` lists what is done, so that a new session can continue.

**Limits.** The map does not use the BLS files that H3 needs and does not run the backtest. It goes out of date, so the Researcher checks it again in weeks 7-8. The seal is a rule, not a lock: the owner can open the files at any time.
