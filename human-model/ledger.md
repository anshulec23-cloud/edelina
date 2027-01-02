# Ledger

Append only. H1 guesses are sealed by the phone program (PLAN.md section 13), which adds them here after the last H1 test. `recorded_at` is GitHub's
time and `predicted` is a proportion from 0 to 1. The first prediction for a `test_id` in this file stands. `code/scoring.py` reads the Predictions and
Tested skills tables, so keep their columns.

## Predictions

| recorded_at | test_id | skill | predicted | model_version |
|---|---|---|---|---|

## H2 study plans

The coach writes its plan for the AI-method topic here before study starts.

| recorded_at | pair_id | topic | plan | model_version |
|---|---|---|---|---|

## Tested skills

Named by the owner before the first test. They do not change later. Write each name in `raw/tests.csv` exactly as it is here.

The owner accepted the limits on 2027-01-01. They keep the 16 skills and the 5 probe topics apart.

| listed_at | skill | limits for the test writer |
|---|---|---|
| 2026-12-31 | probability/statistics | |
| 2026-12-31 | logic | |
| 2026-12-31 | charts/data | |
| 2026-12-31 | Python | |
| 2026-12-31 | argument analysis | |
| 2026-12-31 | economics/finance | |
| 2026-12-31 | physics/engineering | |
| 2026-12-31 | biology/health | |
| 2027-01-01 | algebra and calculus | no probability |
| 2027-01-01 | chemistry | no biochemistry or thermodynamics |
| 2027-01-01 | geography and earth science | |
| 2027-01-01 | world history | no art |
| 2027-01-01 | psychology | no language or statistics questions |
| 2027-01-01 | computer networks | |
| 2027-01-01 | agriculture and food | no nutrition, health or fibre crops (textiles) |
| 2027-01-01 | logistics and operations | no pricing, finance or chart reading |

## Probe topics

The owner lists all five before the first probe (PLAN.md section 11). None may be one of the 16 tested skills or be used in H2.

| listed_at | probe_id | topic | time of day | question type (before the probe) |
|---|---|---|---|---|
| 2026-12-31 | p1 | music theory | morning | |
| 2026-12-31 | p2 | contract law | afternoon | |
| 2026-12-31 | p3 | art history | evening | |
| 2026-12-31 | p4 | linguistics | morning | |
| 2026-12-31 | p5 | textiles | afternoon | |

**Study method for all five probes** (set by the owner, 2027-01-01): 8 minutes reading one short written text, then 12 minutes recalling it from memory and checking. A chat that has not seen the questions
writes the text. No AI help during study.

## World map opened

The owner fills this in after checking the profile report (PLAN.md section 12).

| report_checked_on | map_opened_on |
|---|---|
| not checked: the report is not due until the end of week 6 | 2027-01-02, by the owner's choice |

Note, 2027-01-02. The owner chose to open the map before the profile report, and asked for it to be recorded here. The chat that wrote this row has read none of it, because
`.claude/settings.json` still blocks `world/sealed/`. Whether the owner has read any file is not known to that chat. If so, the owner adds which files and when.

## Results

| date | hypothesis or test_id | result | raw entry_ids | model_version |
|---|---|---|---|---|

## Failures

| date | what failed | consequence under PLAN.md | model_version |
|---|---|---|---|
| 2027-01-02 | The owner chose to open the sealed world map before the profile report was checked (section 12) | The profile report names this as another possible explanation, above all for free-hour choices, economics/finance, and the industry topics among the skills and probes (agriculture, logistics, textiles). No H1, H2 or H3 rule changes. No data had been collected | see the commit |
| 2027-01-02 | Market research was done before the profile report (section 11): `research/` and `research2/` on 1 and 2 January, `brain/` and `labs/` on 2 January, `research3/` on 2 January at the owner's request. The first two were not logged when they were made. The dates on which the owner read them are not known | The profile report names this as another possible explanation for free-hour choices and for economics/finance, physics/engineering, logic and probability/statistics scores. Directions are still chosen only after the report | see the commit |
