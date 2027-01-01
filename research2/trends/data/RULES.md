# Data scans and tests: rules written before any result was seen (2027-01-01)

Seen beforehand: that the services answer, the column names, the first three topic counts for 2026, and the last two rows of the US job file.

## Scans (they find candidates, they prove nothing)
| # | Scan | Rule |
|---|---|---|
| S1 | OpenAlex: 4,516 research topics, journal and conference articles per year 2012-2026 | Share of all articles. Rank by growth in share 2023 -> 2025 and 2024 -> 2026. At least 300 articles in the base year. 2026 is incomplete, so a topic must also have grown in 2023 -> 2025 to be named |
| S2 | Rising phrases in titles: random samples of 2023 and 2026 titles (40,000 each) | Two- and three-word phrases. Rank by log-odds with a smoothing prior. Then count the phrase exactly by year in OpenAlex |
| S3 | Indeed job adverts by sector, all countries in the file, to 2026-12-04 | 12-month change, minus the country's total change |
| S4 | GitHub: new public repositories by topic word, 2024, 2025, 2026 | Share of all new repositories. Counts can be inflated by automated accounts |

## Tests (does this kind of signal predict anything?)
| # | Signal | Predicts | Pass rule |
|---|---|---|---|
| R1 | Topic's growth in share over 2 years | Growth in share over the next 2 years, with one year's gap so the two do not share a count | Mean rank correlation above 0 in every window, and above 0.10 on average |
| R2 | Small topic (100-1,000 articles) whose share rose 50% or more in 2 years ("breakout") | Share another 25% higher 3 years later | At least double the rate for all small topics |
| R3 | Acceleration: last year's growth minus the year before | As R1 | Same, after removing what R1 already explains |
| R4 | Job-advert growth in a sector relative to its country, 12 months | Same, next 12 months | Mean rank correlation above 0.10, and same sign in at least three quarters of country-years |

Windows: R1-R3 use signal years from 2014 to the last year whose outcome ends in 2025. 2026 is never an outcome, because it is incomplete.
All variants run will be reported. Windows overlap, so there are fewer independent tests than rows.
