# PLAN.md: Project Blank Canvas

Version 1.5, frozen on 2027-01-01 at the owner's instruction. It replaces version 1.4, changes the rules of H1, H2 and H3 after an audit (sections 3 and 6) and adds phone logging (section 13). No data had been collected.

## 1. Question
Can AI learn how one person works, study the economy, choose a direction and help that person get there, with evidence for each step?

## 2. Rules
- The subject starts as "an engineer". No preset field or country, and past achievements are not used as evidence.
- Legal and practical limits (visa, licence, citizenship, money, time) are gates.
- `raw/` data is never edited by AI. A fixed program may add rows that copy the subject's own replies and their marks. It never changes a row. Corrections are added as new entries.
- Every claim has evidence, a confidence level and a disproof condition.
- Agreement between models is not evidence.
- Existing study and work obligations come first.
- No rule changes after the first real result.

## 3. Hypotheses
- **H1, the model knows the subject.** Before each test the AI predicts the subject's percentage score on that one named test. There are 16 skills, named with their limits in the ledger before the first test, with one 10-question test each per week in weeks 1-6. The first test in a skill has no earlier score, so this gives 80 predictions. Missed tests can be made up until the end of week 8 (28 February 2027). H2 tests and any test outside this schedule are refused and change nothing.
  - *When a guess counts.* The guess for a test must be sealed after the latest earlier mark in that skill and before the test is sent. The time is the one GitHub records, never a typed time. The first guess in the file stands; a later one is ignored. A missing or late guess does not count.
  - *Hidden.* The subject sees no guess until the last H1 test is marked. Seeing one early is recorded under Failures, and that prediction does not count.
  - *Ten rivals.* Each rival is a fixed formula that uses only the marks that existed when the guess was sealed. "Own average" is the plain average of the marks in the skill. "Overall average" is the average of the own averages of all skills. "Halfway" is midway between the two. "Age" is the average number of weeks from the marks in the skill to the test. Results are kept between 0% and 100%. (1) The section 4 Beta estimate. (2) The last score in the skill. (3-7) Halfway plus 0, 2, 4, 6 or 8 points times age. (8-9) Overall average plus 0 or 4 points times age. (10) Halfway plus measured growth times age, where measured growth is the average of the skill's own straight-line trend and the mean trend of all skills, and a skill with one mark has a trend of zero.
  - *Pass.* Over the 80 predictions, AI mean absolute error is at least 5% lower than that of every rival ("5% lower" is relative: at most 0.95 times), and a paired one-sided sign-flip test against every rival gives p < 0.20. With fewer than 80 predictions by the deadline, H1 is incomplete, which is not a pass. A pass means the AI beat these ten formulas. In simulation, ordinary formulas passed 0-6% of the time, a formula tuned in hindsight up to 31%, and an AI that knew the exact level 84-98%, or 46% if the skills are nearly alike.
- **H2, the coaching helps.** Over 30 matched topic pairs, AI-chosen study beats a fixed method (self-testing with spaced review) on a 30-item test, less any left-out questions (section 6), taken 7 days later. Each pair's difference is the AI-method score minus the fixed-method score, in percentage points. H2 passes only if the mean difference is at least 5 points and a one-sided paired sign-flip test on the 30 differences gives p < 0.025. Ties count as zero and stay in. H2 does not pass with more than 3 unfinished pairs. Simulated power for a true gain of 10 points, ties included: 99% if paired topics are equally hard, 92% if their gap varies with a standard deviation of 10 points, 78% if 15. These figures assume all 30 pairs are finished. A fail means "not shown", not "no effect". **The false-pass rate may reach 10%.** With an honest log and every pair finished, useless coaching passes about 2% of the time. If hard pairs are abandoned, practice questions overlap the test and marking is kind, all at once, it passed 8-10% of simulated runs even with the safeguards in section 6, and about 20% if the overlap check finds only half of the matches. So a pass is weaker evidence than p < 0.025 suggests.
- **H3, the shortage signal is useful.** The test uses United States data only (BLS OEWS national files), so a pass or fail says nothing direct about any other country. It needs one file for every year from 2010 to 2025, which gives 8 test years, 2013 to 2020; other years are not used. H3 is incomplete with fewer than 8 test years. This tests only the shortage signal in `code/backtest.py` (standardised employment growth plus standardised median-wage growth). It does not test V_j, and a pass is not evidence for V_j. The signal measures growth, so a pass does not show a shortage of workers. It uses growth over the 3 years up to year t. The outcome is growth in employment times median pay from year t+2 to year t+5, minus the average job's. The 2-year gap is there because each BLS file pools three years of surveys, which would otherwise create a false trend. Jobs with at least 10,000 workers in year t are ranked; those without the same code and usable figures in years t-3, t, t+2 and t+5 are left out and counted. The score is the mean excess outcome of the 20 top-ranked occupations, averaged over all test years. H3 passes only if the shortage score is higher than both (a) the momentum score and (b) the 99th percentile of the scores of 10,000 random rankings. To allow for overlapping years, each random ranking shuffles whole score histories among occupations present in the same test years, and uses the same shuffle in every year. The random seed is 0. H3 must pass both (a) and (b) twice: once with all jobs, and once with only the jobs that the official BLS list (2010 SOC to 2018 SOC) maps one-to-one to the same code, so not split, merged or recoded. If H3 fails, the shortage signal is not used. If it passes, it may help shortlist directions but never sets p_j, B_j or C_j. The backtest is not run on real data before this plan is frozen.

## 4. Maths
- Skill: success rate theta ~ Beta(a, b), from Beta(1, 1). Each result is weighted by 0.9^(age in weeks). a adds weighted correct answers, b adds weighted wrong ones.
- Direction j: V_j = p_j * B_j - C_j. B and C are in the same money units over a stated period. Use ranges, run 10,000 draws and count how often each option ranks first.
- "Carry on as now" is always an option and scores zero. B and C are measured against it.
- Loss gate: the most the owner can lose, beyond the Claude subscription, is 4,000 Indian rupees in total for the whole project. A direction whose worst-case loss is above what is left of that is out, whatever its V_j.
- p_j is a guess until tests narrow it. Label it as one.

## 5. Stages
Week 1 starts on Monday 4 January 2027 if phone logging (section 13) works by 21:00 Kuwait time on 3 January 2027. Otherwise it starts on Monday 11 January 2027, and every later date in this plan moves by 7 days. `protocol/START_DATE` holds the date in force. All project work together is at most 10 hours a week. No break is planned.

| Weeks | Work | Exit condition |
|---|---|---|
| 0 | Critique, fix, freeze. AI agents may start the sealed world map (section 12) | Owner approves |
| 1-6 | Measure the subject: H1 tests and user profile (section 11) | Baseline skills, hours and sleep; profile report |
| 7-8 | Only after the profile report: open the sealed map, check and update it, backtest, choose directions. Finish H1 (make-up tests until week 8) | Three unlike directions, each with a pass mark |
| 9-20 | Test all three; run H2 (30 pairs, 2 a week, weeks 9-23) | Pick one, or none |
| 21-52 | Build the chosen direction; finish H2 (last tests in week 24) | Monthly review |

## 6. H2 procedure
1. Choose two topics of similar difficulty that share no content. No topic is used twice, and none may be a tested skill or a probe topic. All pairs are numbered 1 to 30 in order, with no gaps. A chat that is not the coach judges, before the coin flip, whether the two topics are of similar difficulty for the subject. If not, the pair is replaced before the flip.
2. A separate chat, using a model from a different lab than the coach's, writes both tests: 30 multiple-choice items each, with an answer key fixed before the test. It is not told which topic has which method. Neither the subject nor the coach sees the tests. Only then does a program flip the coin and publish it. The topics, pair number and coin can never be corrected. A mistake makes the pair unfinished.
3. Study each topic for 45 minutes in total, with the same materials and tools for both.
   - Fixed method: three 15-minute sessions on days 1, 3 and 5. Read and self-test first, then self-test only. Test on day 12.
   - AI method: the coach may change the order, explanations, practice questions and timing, nothing else. It writes its plan in the ledger before study starts.
   - The coach saves every practice question and worked example it gives. Questions used for the fixed method are saved too. For the fixed method, the last session ends at least 4 days after the coin flip.
4. Test without AI 7 days after the last study session on that topic.
5. After both topics are tested and before any mark is shown, a fresh chat compares the saved practice questions with both tests, without knowing the methods. A test question that asks for the same fact or the same solution as a practised one is left out for that topic. If more than 10 of 30 are left out of either test, the pair is unfinished. A program then marks both topics from the answer keys. The score is the percentage correct of the questions that remain.
6. All 30 assigned pairs are analysed. A pair that breaks this procedure counts as its actual difference or zero, whichever is lower. A pair not finished by the end of week 24 (20 June 2027) counts as -10 points. This is the main analysis and alone decides H2. The average of finished pairs is also reported, but cannot change the verdict. With more than 3 unfinished pairs, H2 does not pass. No mark is shown to the subject until both topics of the pair are graded.

## 7. Stop rules
- A direction that misses its pass mark is dropped.
- H1 fails: do not use the subject model for decisions.
- H2 fails: use the fixed study method.
- Average sleep below 7 hours in a week: reduce workload.
- When time is short, cut direction work first, then H2.
- The subject can stop at any time, for any reason.

## 8. Success after one year
- Outsiders pay for, use or select the subject's work. Each direction's pass mark names an outside event, a number and a date.
- Prediction error has fallen: in week 50 each of the 16 skills gets one new 10-question test, and the AI's mean absolute error on these is lower than its H1 average.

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
    code/            backtest.py, scoring.py, user_profile.py, rule_checks.py, niches.py, phone.py and tests
    phone/           what the phone program has stored: times, sealed tests and sealed guesses
    .github/         runs the phone program

Keep the repository private. Record the date and model version for every output.

## 10. Roles and prompts

### Builder (Claude Code, Opus 5.6)
> Read PLAN.md. Do not start any stage or collect data. Create the folder structure, log templates and scoring code with tests. List every ambiguity and assumption. Then stop for approval.

### Critic (GPT-6.3 Astra, or another lab's model)
> Try to break PLAN.md. Find confounds, leakage, weak measurements, statistical errors, unsafe steps and prior research that already answers it. Rank problems by severity and give a fix for each. Do not praise.

### Judge (Claude Fable 5.2, or a fresh Opus session)
> You get PLAN.md and the Critic's report. Decide for each criticism: accept or reject, with evidence. Mark what is unresolved. Propose exact text changes. Do not approve the plan yourself.

### Test writer, predictor and matching checker (separate chats)
> Follow `protocol/phone/AI-STEPS.md`. Write only what your role asks for, seal it before sending, and never repeat a question, an answer or a guess in a message the subject may read.

### Map makers and challenger (any time, sealed)
> Follow section 12. Describe each industry from cited sources, with dates and ranges. A separate agent challenges the entries and the top-ranked niches. Score only by the rules committed before the search. No career or investment advice and nothing about the subject. Write only in `world/sealed/` and report only progress.

### Researcher (weeks 7-8, only after the profile report)
> Start from the sealed map and update it. Map value chains from raw inputs to customers across all fields and countries. Screen broadly, then study the strongest candidates. Cite a source and date for each number, give ranges and state what would change your view.

### Coach (from stage 1)
> Before each test, seal your predicted score (section 13). Never look at a test before the subject has taken it. Teach using only the assigned method. Never edit raw data. Report failures plainly.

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

**Probes.** One in each of weeks 1-5, with retests in weeks 2-6. Each takes 40 minutes: test (5), study (20), test (5), hard problem (10). The retest takes 5. The owner lists five unfamiliar, unlike topics in the ledger before the first probe. A probe topic cannot be repeated, reused in H2, or overlap the 16 tested skills. A separate chat writes the tests and the hard problem for each topic. No answers or marks are shown until after the retest. Probes rotate between morning, afternoon and evening.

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

## 13. Phone logging
The subject answers messages in the GitHub app. A fixed program, `code/phone.py`, does the rest. It changes no pass rule.

**What it does.** It sends tests, takes every time from GitHub, marks multiple-choice answers from a key, adds rows to `raw/`, flips the H2 coins and refuses anything outside the schedule. A reply that was edited before it was read is refused. Times are never typed.

**Sealing.** Tests, answer keys and guesses are encrypted before they are stored. The key is a GitHub secret that only the program reads. A question appears only when the subject asks to start that test. H1 guesses are opened after the last H1 test is marked or at the end of week 8, and then copied to the ledger.

**Working means** that the practice run is finished on the subject's phone and all 16 tests for week 1 have been received, both before the time in section 5. The program then sets the date to 4 January by itself. If it does nothing, the date stays 11 January.

**Not covered.** Free hours and probes are still logged by hand. The program never reads `world/sealed/`. Make-up tests in economics/finance are taken before the map is opened.

**Limits.** Multiple choice gives about 25% for pure guessing. The seal stops accidents and false times, not an owner who wants to cheat.
