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

## Probe topics

The owner lists all five before the first probe (PLAN.md section 11). None may be one of the 8 tested skills or be used in H2.

| listed_at | probe_id | topic | time of day |
|---|---|---|---|

## Results

| date | hypothesis or test_id | result | raw entry_ids | model_version |
|---|---|---|---|---|

## Failures

| date | what failed | consequence under PLAN.md | model_version |
|---|---|---|---|
