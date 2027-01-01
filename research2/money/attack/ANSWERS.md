# Answers to the two attacks

Written 2027-01-01. Two agents who did none of the work attacked it: one the markets and tests, one the companies. I checked the points that change results again before accepting them. Files now hold corrected text; git history shows the originals. The attackers are the same kind of AI as the researchers, so their agreement is not evidence.

## Markets and tests (`ATTACK-markets.md`)
| ID | Answer | What was done |
|---|---|---|
| S1 Same payer counted twice | **Accepted** | The rule now binds every market. Chip equipment passes on V+C. Grid and data-centre trades moved to "one chain of money". Drug manufacturing is out |
| S2 Drug manufacturing | Accepted | V "?", C 1, O 1. It had been ranked first |
| S3 Utility sample mislabelled | Accepted, rerun | My own rerun gives 29 firms, $49.6bn, +15.8%. The attacker has 28 firms, +15.7% (`tests/after_attack.py`) |
| S4 Warnings already fired | Accepted | SoftBank and Rheinmetall confirmed by new searches. I also found Rheinmetall's cut to its 2030 target. The cloud forecast cut and the Neutron delay were not searched again |
| M1 Test was weak | Accepted | Power figures and the weak link outside commodities are in `tests/RESULTS.md`. I did not rerun the simulation |
| M2 Booms rarely repeat | Accepted, rerun | 35% against 29%, over 1,563 industry-years. Same result as the attacker |
| M3 Blue Origin | Accepted | Defence venture +19% |
| M4 Uneven strictness | Accepted | Rule written into `METHOD.md` |
| M5 Turbine proof | Accepted | Better figures used |
| M6 Missing markets | Accepted | Circuit boards scored and researched (`batches/07f`). Others listed as near misses |
| m1 to m6 | Accepted | Six pandemic windows, sales table rerun, notes added |
| m7 AI labels clash | **Partly** | `markets.csv` stands: fission "part", defence "low". `V.csv` labels describe venture money only, which leans more on AI |

## Companies (`ATTACK-companies.md`)
| ID | Answer | What was done |
|---|---|---|
| S1 One advert passes a firm | **Accepted** | Two lists, never added together |
| S2 No beginner pay | Accepted | Table in the report |
| S3 Japan line too low | Accepted, checked | The tax agency gives ¥5.59m for regular staff. Line is ¥11.2m. Techno Ryowa, ispace, Shin Nippon and Digital Grid fail |
| S4 Boom lost Crusoe | Accepted, checked | Confirmed by TechCrunch. Boom is low trust |
| S5 Uneven verdicts | Accepted | Intersect, InCommodities, KAI and LIG Nex1 dropped. Montera and E3 marked conditional |
| M1 Wrong market labels | Accepted | "Aircraft leasing" and "data-centre owners" used in the report |
| M2 Grid bodies | Accepted | Shown apart |
| M3 Directors as ordinary jobs | Accepted | Nucleus and Avid are low trust |
| M4 Old figures | Accepted | In the box at the top of each file |
| M5 Small or unusual groups | Accepted | Noted; Astroscale dropped |
| M6 Overtime assumed differently | Accepted | Trades judged on base pay only. One scale passes: San Jose electricians |
| M7 Old or undated adverts | Accepted | Stated in the report |
| Minor, CSV | Mostly | `passes` is now yes, no or conditional, with a note and a trust column. Grade "A" labels for copied filings in 07d and 07e were left; read them as A- |
| US line not confirmed | **Partly** | A second listing of OECD data shows the same $86,977. The OECD page itself stayed closed |

**Trust table accepted as given** at this point: 10 high, 21 medium, 17 low, 16 dropped. Later checks at the source moved it to 14, 25, 16 and 15. The `checked` column in `streams/trust.csv` shows which verdicts came after the attack.

## Found while answering
- **Circuit boards:** the market qualifies, and none of six employers checked clears the pay line.
- No firm in gas turbines kept a medium or high rating. Arbor Energy was added later from live job data.
- **The attacker's "Drop" for Muon Space was wrong**, and so was my agreement with it. Its live board shows 87% of priced jobs over the line.
