# Ledger

Append only. Record a prediction before its test: `recorded_at` is an ISO time with an
offset, and `predicted` is a proportion from 0 to 1. The first prediction for a `test_id`
stands. `code/scoring.py` reads the Predictions table, so keep its columns.

## Predictions

| recorded_at | test_id | skill | predicted | model_version |
|---|---|---|---|---|

## Results

| date | hypothesis or test_id | result | raw entry_ids | model_version |
|---|---|---|---|---|

## Failures

| date | what failed | consequence under PLAN.md | model_version |
|---|---|---|---|
