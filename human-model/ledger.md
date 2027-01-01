# Ledger

Append only. Record a prediction before its test: `recorded_at` is an ISO time with an
offset, and `predicted` is a proportion from 0 to 1. The first prediction for a `test_id`
stands. `code/scoring.py` reads the Predictions table, so keep its columns.

## Predictions

| recorded_at | test_id | skill | predicted | model_version |
|---|---|---|---|---|

## H2 study plans

The coach writes its plan for the AI-method topic here before study starts.

| recorded_at | pair_id | topic | plan | model_version |
|---|---|---|---|---|

## Tested skills

Named by the owner before the first test. They do not change later. Write each name in `raw/tests.csv` exactly as it is here.

| listed_at | skill |
|---|---|
| 2026-12-31 | probability/statistics |
| 2026-12-31 | logic |
| 2026-12-31 | charts/data |
| 2026-12-31 | Python |
| 2026-12-31 | argument analysis |
| 2026-12-31 | economics/finance |
| 2026-12-31 | physics/engineering |
| 2026-12-31 | biology/health |

## Probe topics

The owner lists all five before the first probe (PLAN.md section 11). None may be one of the 8 tested skills or be used in H2.

| listed_at | probe_id | topic | time of day | question type (before the probe) |
|---|---|---|---|---|
| 2026-12-31 | p1 | music theory | morning | |
| 2026-12-31 | p2 | contract law | afternoon | |
| 2026-12-31 | p3 | art history | evening | |
| 2026-12-31 | p4 | linguistics | morning | |
| 2026-12-31 | p5 | textiles | afternoon | |

**Study method for all five probes** (set by the owner, 2027-01-01): 20 minutes reading one short written text, then recalling it from memory and checking. A chat that has not seen the questions
writes the text. No AI help during study. Time split: 8 minutes reading, then 12 minutes recalling and checking.

## World map opened

The owner fills this in after checking the profile report (PLAN.md section 12).

| report_checked_on | map_opened_on |
|---|---|

## Results

| date | hypothesis or test_id | result | raw entry_ids | model_version |
|---|---|---|---|---|

## Failures

| date | what failed | consequence under PLAN.md | model_version |
|---|---|---|---|
