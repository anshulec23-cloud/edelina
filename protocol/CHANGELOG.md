# Change log

**Version 1.6 is frozen** and replaces version 1.5. Copies of each version are in this folder (`PLAN-v1.0.md` to
`PLAN-v1.6.md`); never edit them.

## 2027-01-02, documents corrected; the plan stays at version 1.6

Requested by the owner; made by Claude (model version in the commit message). **No pass rule and no word of the plan changed.** No data had been collected.

- Version 1.6 (8 minutes reading, 12 recalling) was waiting in an unmerged pull request. It is now in the live plan.
- Ledger: the owner's choice to open the map early, and the market research done before the profile, are logged under Failures.
- `PLAIN.md`: 16 tests a week instead of 8, 8 starting years instead of 10, longer hours for study pairs, all folders listed, and the early research stated.
- Dated correction notes in `research/REPORT.md`, `research2/FINAL.md`, `research2/money/REPORT.md` and `research2/skills/REPORT.md`. Small fixes in `phone/`, `DRAFT-FIXES.md` and `brain/`.
- New: `PROPOSALS.md` (not applied) and `research3/`.

## 2027-01-01, version 1.6: how probe study time is split

Requested by the owner; made by Claude (model version in the commit message). No data had been collected and no probe had been run.

- Section 11: the 20 minutes of study are 8 minutes reading, then 12 minutes recalling from memory and checking, for all five probe topics. Nothing else in the plan changed.

## 2027-01-01, version 1.5: harder tests to fool, and phone logging

Requested by the owner, who chose 16 skills, p < 0.20 for H1 and the 99th percentile for H3; made by Claude (model version in the commit message). **No data about
the subject had been collected**, so the rule against changes after the first real result is not broken. Sections 1, 4, 7 and 12 are the same as in version 1.4.
The reasons and simulations are in `audit/FINDINGS.md` and `DRAFT-FIXES.md`.

- H1: 16 skills with 10 questions, 80 sealed predictions, ten rival formulas. **Two limits are looser:** the margin goes from 10% to 5% and p from 0.05 to 0.20, but
  each must hold against all ten rivals instead of two. Guesses must come after the latest mark in the skill and are hidden until H1 ends.
- H2: multiple-choice tests from another lab's model, a coin flipped by a program, no corrections, practised questions left out, no pass with more than 3 unfinished pairs.
  The plan now says that the false-pass rate may reach 10%.
- H3: a 2-year gap before the outcome, 8 test years (2013 to 2020), 99th percentile.
- Section 5: week 1 is 4 January if phone logging works by 21:00 Kuwait time on 3 January, else 11 January. `START_DATE` says 11 January until the program changes it.
- Section 13, `code/phone.py`, `.github/workflows/phone.yml` and `protocol/phone/`: phone logging. Section 2 lets a fixed program add rows to `raw/`.
- The 8 new skills and the five limits the owner accepted are in the ledger.
- `scoring.py` and `backtest.py` follow the new rules. `rule_checks.py` is kept as a record of the old ones.
- Claude's choices, not the owner's: 21:00 as "evening", and that "working" includes having the 16 tests for week 1.

## 2027-01-01, version 1.4: how the probes are run

Approved by the owner; wording by Claude (model version in the commit message). No data about the subject had been collected. **Sections 1, 2, 3, 4, 6, 7 and 8
are word for word the same as in version 1.1**, and no code that scores H1, H2 or H3 changed. A test compares the copies. Only section 11 changed.

The owner accepted four of the five changes suggested in `evidence/measurement-review.md` (table C):

1. W4, yes: the 30 questions for a topic are one pool, split at random into the three tests.
2. W6, yes: focus is rated before the hard problem.
3. W13, yes: one question type per topic, recorded in the ledger.
4. W20, yes: one study method for all five probes. The owner chose it: 20 minutes reading one short text, recalling it from memory and checking, with no AI help.
   A chat that has not seen the questions writes the text.
5. W14, no: a second chat does not mark one probe again in week 6.

Claude filled in three details: the questions are written from the finished text, the five texts are about the same length, and the subject does not see a text early.

## 2026-12-31, version 1.3: niches and rankings in the sealed map

Requested by the owner; wording by Claude (model version in the commit message). No data about the subject had been collected. **Sections 1, 2, 3, 4, 6, 7
and 8 are word for word the same as in version 1.1**, and no code that scores H1, H2 or H3 changed. A test compares the copies.

- Section 12: at least 100 niches are scored on seven measures, 30 are studied in depth and the top 10 are attacked and get predictions. This replaces the
  target of 20 industries and the ban on rankings. The seal stays, and so does the ban on advice and on anything about the subject.
- `protocol/world-research/RULES.md` holds the scoring rules, committed before any niche was searched for. `BRIEF.md` holds the agents' instructions.
- New `code/niches.py`, with tests, checks the score files and runs the 10,000 random weightings. `world/PROGRESS.md` lists finished work.
- Added while the work ran, with dates in `RULES.md`: one common method for growth in investment, hiring and patents (before any ranking); a correction of 21 figures
  distorted by one country in one year (after the first ranking, before any attack), which is why 33 niches were studied and not 30; a strict reading of two
  measures (during the attacks). Known weaknesses are listed there.
- `.claude/settings.json` was added last, because the agents needed to read the folder while they worked.
- The 28 industry entries made under version 1.2 stay as unranked background.

## 2026-12-31, version 1.2: sealed world map

Requested by the owner; wording by Claude (model version in the commit message). No data had been collected, so the rule against
changes after the first real result is not broken. **Sections 1, 2, 3, 4, 6, 7 and 8 are word for word the same as in version 1.1**, and
no code that scores H1, H2 or H3 changed. A test compares the copies.

- New section 12: AI agents may map at least 20 industries now, in `world/sealed/`. Nobody else opens it until the owner has checked the
  profile report.
- Section 5 (weeks 0 and 7-8), section 9 (file list), section 10 (new map-maker role; the Researcher starts from the map) and section 11
  (one exception sentence) follow from that.
- The ledger has a line for the opening date. `human-model/CLAUDE.md` bars the coach and the profile chat from the folder.
- `world/README.md` explains the seal. `.gitattributes` hides the folder's text in pull requests, and `.claude/settings.json`
  stops Claude Code from reading it.
- Added `protocol/evidence/measurement-review.md`, a review of ways to measure interest, retention and learning. It changes no rule.

## 2026-12-31, skills and probe topics named

Chosen by the owner, who confirmed version 1.1; recorded by Claude. No plan text or rule changed, and no data existed.

- `human-model/ledger.md`: the 8 tested skills and the 5 probe topics. The order and time of day of the probes are Claude's default.

## 2026-12-31, version 1.1: user profile

Requested by the owner, who then approved the freeze; made by Claude (model version in the commit message). No data had been collected, so the rule against changes after the
first real result is not broken. **Sections 2, 3, 4, 6, 7 and 8 are word for word the same as in version 1.0**, and `scoring.py` and
`backtest.py` are unchanged. A test compares the two copies.

- New section 11: interest, focus, peak hours, learning speed, 7-day retention and persistence in weeks 1-6. Exploratory, no pass rule,
  at most 110 minutes a week.
- Section 5: weeks 1-4 and 5-8 become 1-6 and 7-8. Market research, the backtest and direction choice wait for the profile report, so
  they have 2 weeks instead of 4. H1 and H2 dates are the same.
- Section 9 lists the new files. Section 10: the Researcher starts in week 7.
- New templates: `profile_sessions.csv`, `profile_free_hours.csv`, `profile_probes.csv`, `profile-report.md`.
- New `code/user_profile.py`, with tests, summarises the logs. The ledger has a table for probe topics.

## 2026-12-31, version 1.0 frozen

Approved by the owner; made by Claude (model version in the commit message). The text is the version 0.2 draft with only the
version line changed. No data existed, and the backtest has not been run on real data.

## 2026-12-31, version 0.2 after the critique

Approved by the owner (11 changes); made by Claude (model version in the commit message). No data existed, and the backtest
has not been run on real data. **No pass rule was loosened.** -10 remains the main H2 analysis.

- H1: target, "relative" 10%, 8 skills x 20 questions x 6 weeks, make-up tests until the end of week 8, H2 tests excluded.
- H2: both methods defined, 45 minutes per topic, same materials and tools, no shared or repeated topics, coin flip after
  the tests are written. The finished-pairs average is reported but cannot change the verdict.
- H3: outcome and job rules written down. **Stricter:** it must also pass with only the jobs whose code did not change.
- Directions: "carry on as now" always included at zero; loss gate; pass marks name an outside event, a number and a date.
- Dates and limits set by the owner: start 4 January 2027, 10 hours a week, no planned break, and a maximum loss of
  4,000 Indian rupees in total beyond the Claude subscription.
- Stop rules, success measure in week 50, scope of conclusions, and no rule changes after the first real result.
- `code/scoring.py`: `h1` counts only 20-question tests taken by the end of week 8. `h2` treats wrong study time, an early coin flip or a
  repeated topic as a broken pair, and its deadline is now fixed in the code instead of typed in. `h3` runs twice and
  needs the BLS crosswalk file. `directions` adds "carry on as now".
- `code/backtest.py` reads that crosswalk, and also counts jobs dropped for having no earlier figure.
- `code/rule_checks.py h3` reproduces the H3 figures in `RULE_FLAWS.md`.

## 2026-12-31, PLAN.md tidy-up

Requested by the owner; made by Claude (model version in the commit message). No rule changed.

- Added the update date, the current file list (section 9) and a note that study minutes per topic are still
  unset (section 6, step 3).

## 2026-12-31, pass-rule fixes

Approved by the owner (option B for all three flaws in `RULE_FLAWS.md`); made by Claude (model version in the
commit message). No data existed, and the backtest has not been run on real data.

- H1, section 3. Added: AI error must also be at least 10% lower than repeating the last score.
- H2, section 6. Before: an unfinished pair counts as zero. After: it counts as -10 points. Both topics are graded
  together and no mark is shown until both are graded.
- H3, section 3. Added: at least 10 test years, the files required are 2010 to 2025, and the test is US data only.
- `code/scoring.py`, `code/backtest.py` and the tests follow the new rules. Missing years give "incomplete" and no scores.

## 2026-12-31, audit

Requested by the owner; made by Claude (model version in the commit message). No data existed, no real data
was used, and **no pass rule changed**.

- PLAN.md section 6, step 2: the test writer is not told the methods, and the coach does not see the tests.
  Before, only the subject was barred, so the coach could have taught to the test.
- PLAN.md section 10, Coach, and `human-model/CLAUDE.md`: never look at a test before it is taken.
- `code/backtest.py` now stops with a message instead of giving a wrong answer when an occupation appears
  twice (a file split by area or industry), when a file has no usable rows or no group column, or when two
  files share a year. A comment wrongly said the ranked list uses no later information; corrected.
- `code/scoring.py` also prints the last-score error (H1), pairs with only one topic tested (H2) and
  occupations dropped (H3). None of these affects a verdict. Zero or negative study time is rejected.
- Added `PLAIN.md`, `protocol/RULE_FLAWS.md` and `code/rule_checks.py`, which produces the figures in it.

## 2026-12-31

Requested by the owner; made by Claude Opus 5.6.

- PLAN.md section 10, Builder heading: Opus 5.5 changed to Opus 5.6.
- Sonnet 5.5 to 5.6 was also requested, but PLAN.md does not mention Sonnet, so nothing changed.
- Added the section 9 folders, log templates, `code/scoring.py` with tests, and `protocol/AMBIGUITIES.md`.
- `backtest.py` was already in `code/` and is unchanged.
- No data collected and no stage started.

## 2026-12-31, H1 pass rule

Approved by the owner; made by Claude Opus 5.6. No data existed, so no result influenced this.

- PLAN.md section 3, H1. Before: at least 10% lower error than "reusing the last score in that skill".
  After: at least 10% lower than the section 4 Beta estimate made from the same earlier data, and a
  paired sign-flip test with p < 0.05.
- One-sided was Claude's choice; the owner has not confirmed it (AMBIGUITIES.md, item 1).
- `code/scoring.py` and its tests follow the new rule. The last-score comparison is removed.
- H2 and H3 are unchanged. New wording is drafted for them outside the repository, not applied.
- The backtest must not be run on real data before the freeze (owner's instruction).

## 2026-12-31, H2 and H3

Approved by the owner; made by Claude Opus 5.6. No data existed, and the backtest has not been run on real data.

- H1: the owner confirmed the one-sided test.
- H2, section 3. Before: at least 15 wins in 20 pairs. After: 30 pairs, 30-item tests, a mean gain of at
  least 5 points, and one-sided sign-flip p < 0.025. Power figures are for 30 pairs.
- H3, section 3. Before: beat momentum. After: beat momentum and the 95th percentile of 10,000 random
  rankings. It now says it tests only the shortage signal, not V_j.
- Section 5: H2 runs 2 pairs a week in weeks 9-23, with last tests in week 24. This overlaps the start of
  the build stage; the other stage dates are unchanged.
- Section 6: step 2 sets 30 items; new step 6 covers broken and unfinished pairs, with a week 24 deadline.
- `code/scoring.py` and its tests follow the new rules. `code/backtest.py` was split into two functions
  so the scoring can reuse its rankings; its output is identical on made-up data.
