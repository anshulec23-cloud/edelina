# Answers to the attack

Written 2027-01-01. Each point in `ATTACK.md` was accepted, partly accepted or rejected. Surprising claims were checked again by search first. Batch files now hold the corrected text; git history shows the originals.

| ID | Answer | What was done or why not |
|---|---|---|
| A1 NANC lead stale | Accepted | Table row and text corrected |
| A2 "Works" used too freely | Accepted | T6 and T12 downgraded, and the labels in section 5 of the attack changed in each file. T11 stays |
| A3 Nvidia | **Partly** | The resignation (11-12 November) and reinstatement (22-23 November) are confirmed by company releases. Two searches found nothing on a late filing or weak controls, so those claims are left out |
| A4 Chip export law | Accepted | Passed by both houses on 20-21 December. It was due to become law on about 1-2 January. Start not confirmed |
| A5 Copper tariff | Accepted | Confirmed by a White House fact sheet |
| A6 Memory forecast | **Partly** | The 31 December cut covers PC memory. The +3-8% forecast for all conventional DRAM, from 29 December, was not withdrawn. Chance raised to 65%, not 68% |
| A7 Robotics contest closed | Accepted | Marked closed |
| A8 Energy contest misread | Accepted | Paper opened: "typically after a poor performance during the early stages" is right |
| A9 Unlike counts | Accepted | Prediction rewritten |
| A10 SK hynix pay | **Accepted, but both numbers were wrong** | The attacker used 73m won for the first half of 2025. The company's report says 117m. So 240m needs 96m in the second half of 2026, against about 68m a year before. Chance cut to 25% |
| A11 Fed rate | Mostly | 78%, not 80%: big shocks usually bring cuts |
| A12 One bet counted many times | Accepted | Predictions are grouped by shared cause in `predictions.csv` and `REPORT.md`. Nearly decided ones are kept apart |
| A13 Odds | Mostly | Most moved to, or close to, the attacker's figure. See `predictions.csv` |
| A14 Fitch default rate | **Rejected** | The attacker gave 5.2% for July and August. Reports on Fitch give [6.1% and 6.3%](https://www.webull.com/news/15578827387765760), with 6.0% in April, 6.2% in October and 5.8% in November. That does move slowly. Fitch may publish more than one measure, so the prediction names the 5.8% series. Chance stays 58% |
| A15, A16 T4 and "prices" wording | Accepted | Corrected |
| A17 Kaggle overstated | Accepted | Corrected |
| A18 Clashing verdicts | Accepted | Credit and oil futures wording aligned |
| A19 Missing official data | Accepted | Rule added to M2, M5, M6 |
| A20-A36 Minor | Accepted | Corrected, except that in A22 the two cases were noted, not deleted, because the rule was fixed before the run |
| Omissions | Accepted | Crypto, Africa, Latin America and South-East Asia are in `batches/09-gaps.md` |

## Second attack (`ATTACK-B.md`, on tests B1-B6)
| ID | Answer | What was done |
|---|---|---|
| BB1 Financial conditions | Accepted after a re-run: step-by-step score 0.51 | Relabelled "not useful" |
| BB2 Yield curve | Accepted | Keeps "predicts by the rule", with the recent miss stated beside it. The older "Weak" label in `01-macro.md` now points to this test |
| BB3 Capital spending | Accepted | "Too small to use" |
| BB4 Hardware odds | Accepted, with its own number | Prediction F1 counts the June 2026 peak and uses 50%, between the 37% base rate for first boom months and the attacker's 55% |
| BB5-BB10 | Accepted | Ranges, warnings and verdicts added |

## What the attack did not settle
- San Francisco pilot pay, Quadrature pay and the 13.7% share of late Congress reports each rest on one source.
- No independent source was found for the exact $207bn of capex in the third quarter.
- The attacker is the same kind of AI as the researchers, so it may share their blind spots. **Agreement between them is not evidence.**
