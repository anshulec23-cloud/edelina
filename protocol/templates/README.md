# Log templates

Empty headers only. Once a stage is approved, the owner copies each file to the place below.

| Template | Copy to | Written by |
|---|---|---|
| `tests.csv` | `human-model/raw/` | Owner, one row per test |
| `daily.csv` | `human-model/raw/` | Owner, one row per day |
| `h2_assignments.csv` | `human-model/raw/` | Owner, before study starts |
| `h2_results.csv` | `human-model/raw/` | Owner, two rows per pair (one per topic) |
| `directions.csv`, `sources.csv` | `world/` | Researcher |
| `wiki-claim.md` | `human-model/wiki/<claim>.md` | AI or owner |

Predictions go straight into `human-model/ledger.md`.

For H3, the owner supplies the BLS OEWS national files (United States only) for **every year from 2010 to 2025**, saved as
`oews_2010.csv` to `oews_2025.csv`. The same folder needs the
[BLS list of job-code changes](https://www.bls.gov/soc/2018/soc_2010_to_2018_crosswalk.xlsx), saved as
`soc_2010_to_2018_crosswalk.csv`. Do not run the backtest on them before the plan is frozen.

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
  The other topic gets the fixed method.
- `p` runs from 0 to 1. `b` and `c` use one `money_unit` and one `period` for every direction.
