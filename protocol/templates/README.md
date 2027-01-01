# Log templates

Empty headers only. The phone program (PLAN.md section 13) creates and fills `tests.csv`, `daily.csv`, `h2_assignments.csv`, `h2_results.csv` and the skill-test rows of
`profile_sessions.csv`. The owner copies the others to the place below once a stage is approved.

| Template | Copy to | Written by |
|---|---|---|
| `tests.csv` | `human-model/raw/` | Owner, one row per test |
| `daily.csv` | `human-model/raw/` | Owner, one row per day |
| `profile_sessions.csv` | `human-model/raw/` | Owner, one row per skill test, probe, retest and free hour |
| `profile_free_hours.csv` | `human-model/raw/` | Owner, one row per free-choice hour |
| `profile_probes.csv` | `human-model/raw/` | Owner, three rows per probe (`before`, `after`, `day7`) |
| `profile-report.md` | `human-model/wiki/profile-week-6.md` | A chat that made no H1 predictions; checked by the owner |
| `h2_assignments.csv` | `human-model/raw/` | Owner, before study starts |
| `h2_results.csv` | `human-model/raw/` | Owner, two rows per pair (one per topic) |
| `directions.csv`, `sources.csv` | `world/` | Researcher |
| `sealed-entry.md` | `world/sealed/entry-NN.md` | Map makers and the challenger (PLAN.md section 12) |
| `wiki-claim.md` | `human-model/wiki/<claim>.md` | AI or owner |

Predictions are sealed and sent as `protocol/phone/AI-STEPS.md` says. The program adds them to `human-model/ledger.md` after H1.

For H3, the owner supplies the BLS OEWS national files (United States only) for **every year from 2010 to 2025**, saved as
`oews_2010.csv` to `oews_2025.csv`. The same folder needs the
[BLS list of job-code changes](https://www.bls.gov/soc/2018/soc_2010_to_2018_crosswalk.xlsx), saved as
`soc_2010_to_2018_crosswalk.csv`. Do not run the backtest on them before the profile
report is checked (weeks 7-8).

## Profile logs (weeks 1-6)

- `kind` is `skill_test`, `probe`, `probe_retest`, `free_hour` or `report`. Log a missed session with `actual_minutes` 0.
- `focus` and `enjoyment` are 1 to 5: 1 is very low, 3 is average, 5 is very high. Rate straight after the session, before seeing any mark.
  In a probe, rate focus after the second test and before the hard problem.
- `stretch_minutes` and `stretch_solved` (`yes` or `no`) are for probes only. `wanted_to_continue` is `yes` or `no`.
- Use the same `session_id` for a free hour in both files. Log skill test marks in `tests.csv` as before.
- Before each probe, one chat writes the study text. A different chat then gets the finished text, writes 30 questions of one type, replaces any that answer each other,
  numbers them 1-30 and splits them by running `python -c "import random; n = random.sample(range(1, 31), 30); print(n[:10], n[10:20], n[20:])"`: before, after, day 7.
  Do not read the text or the questions early. Write the question type in the ledger.
- Enter probe marks only after the day 7 retest. Then have all three tests graded together.
- `python code/user_profile.py` summarises the logs, flags weeks that reach 2 hours and names reused topics. It gives no verdict.

## Conventions

- H2 marks: keep both answer sheets until both topics are tested, then have them graded together. Enter both rows in
  `h2_results.csv` only after that, so no mark is seen early.

- `entry_id` is unique within its file. Never change or delete a saved row in `raw/`.
  To correct one, add a full new row and put the old row's `entry_id` in `corrects`.
- Columns ending in `_at` are ISO times with an offset, such as `2027-01-04T18:30+03:00`.
  Columns ending in `_on`, and `date`, are `YYYY-MM-DD`.
- `correct` and `total` are whole numbers of marks.
- `tests_written_at` must not be later than `assigned_at`, the time of the coin flip. `study_minutes` is 45 for each topic.
- `pass_mark` names an outside event, a number and a date. Leave out "carry on as now"; the scorer adds it.
- `coin`: `heads` gives `topic_1` the AI-chosen method, `tails` gives it to `topic_2`.
  The other topic gets the fixed method. The program flips it, `pair_id` runs from 1 to 30, and no row may be corrected.
- `p` runs from 0 to 1. `b` and `c` use one `money_unit` and one `period` for every direction.
