# Batch 8. Checks at the source, after the attack

Written 1 January 2027 by the lead. Five blocked sites were allowed late in the work. Two helped a lot: a job-board service and the US contract database. **No attacker has checked this file.** Everything in sections 1 to 3 is `full`: data opened and counted by script.

## 1. Every job at 39 firms, not picked adverts
The public job boards of firms in the rising markets, read on 1 January 2027. 3,470 live jobs, 2,777 with a pay range. Script and rules: `tests/job_boards.py`. Every job: `tests/job_boards.csv`. Pay is the middle of the stated range. Line: $174,000.

**Experience decides it.** By the most years any one advert names:

| Years named | Jobs | Middle pay | Over the line |
|---|---|---|---|
| 1-2 | 347 | $120,000 | **5%** |
| 3-4 | 354 | $134,520 | **14%** |
| 5-7 | 878 | $165,000 | **40%** |
| 8 or more | 661 | $198,888 | **70%** |
| None named | 537 | $137,500 | 29% |

Overall 37% of the jobs are over the line. So even in chosen firms in rising markets, most jobs are under it.

**Firms where most priced jobs are over the line**

| Firm | Priced jobs | Middle pay | Over the line |
|---|---|---|---|
| Muon Space, satellites | 97 | $202,500 | 87% |
| CHAOS Industries, radar | 136 | $191,250 | 66% |
| Vannevar Labs, defence software | 32 | $185,000 | 62% |
| Peak Energy, grid batteries | 23 | $175,000 | 57% |
| Neros, drones | 94 | $183,000 | 55% |
| True Anomaly, military spacecraft | 182 | $182,500 | 55% |
| Gridmatic, power trading | 6 | $222,500 | 5 of 6 |
| Lightmatter, photonics | 74 | $185,000 | 57%. No funding, sales or order found since July 2025, so still not listed |

**Firms where a large share is over, mostly senior jobs:** Stoke Space 55% at the top level of each advert but 14% at the lowest; Antora 50%; Hubble Network 50%; Amperesand 48%; Arbor Energy 42%; K2 Space 39%; Astranis 34%.

**Firms where few are:** Rocket Lab 20%, Epirus 20%, New York ISO 18%, Ursa Major 11%.

**Beginners.** Muon's entry-level software job was live at **$151,000-172,000**, 93% of the line. It is the nearest beginner's job found in all this work. Lightmatter's 2027 internships run at $50 to $67 an hour.

**Limits.** An advert is not a hire. Boards over-count engineers and repeat jobs, and do not show technicians already employed. California ranges are high for a costly place. If the line were 5% higher, True Anomaly and Peak would fall under it. The years count is read by script and can misread a sentence.

## 2. What changed
| Firm | Before | Now | Why |
|---|---|---|---|
| Muon Space | Dropped | **High** | 87% of 97 priced jobs |
| CHAOS Industries | Low | **High** | 66% of 136 |
| True Anomaly | Medium | **High** | 55% of 182 |
| Neros | Not checked | **High** | 55% of 94. $250m raised August 2026 ([report](https://www.therobotreport.com/neros-technologies-raises-250m-to-deploy-its-defense-drones-by-the-end-of-2026/)) |
| Vannevar Labs | Not checked | Medium | 62% of 32. Signed a small US contract in September 2025 |
| K2 Space | Low | Medium | About 90 live jobs over the line, though most are under |
| Stoke Space | Not checked | Medium | Depends on level. About $1bn raised September 2026 ([report](https://techcrunch.com/2026/09/08/stoke-space-raises-another-billion-to-rival-spacex-at-re-flying-rockets/)) |
| Arbor Energy, gas turbines | Under the line | Medium | 11 of 26 jobs over. $55m raised October 2025 ([release](https://www.businesswire.com/news/home/20251021233233/en)) |
| Antora Energy, heat batteries | Under the line | Medium | Half of 30 jobs over |
| Hubble Network, satellites | Not checked | Medium | Half of 16. $200m raised September 2026 ([report](https://satnews.com/2026/09/24/hubble-network-secures-200-million-series-c-round-at-1-6-billion-valuation-for-bluetooth-constellation/)) |
| Rondo Energy | Medium | **Low** | Both passing jobs are gone; 1 of 3 priced jobs passes |

**Search summaries were often out of date.** Of 27 adverts cited in batch 7 from these boards, 19 were no longer live. One live range was lower: Amperesand's control engineer is $175,000-210,000, not up to $310,000.

## 3. US government contracts
Contracts signed, by industry, financial years to 30 September. Script: `tests/gov_contracts.py`. Defence data arrives about 90 days late, so 2026 is nearly complete.

| Industry | 2025, $bn | 2026, $bn | Change |
|---|---|---|---|
| Guided missiles and space vehicles | 33.2 | 47.7 | **+44%** |
| Shipbuilding and repair | 37.3 | 49.7 | **+33%** |
| Radar, search and navigation | 18.4 | 23.5 | **+28%** |
| Chips and electronic parts | 2.8 | 3.5 | +26% |
| Aircraft engines and parts | 12.4 | 12.8 | +3% |
| Ammunition, except small arms | 9.1 | 8.4 | **-8%** |
| Small arms ammunition | 1.3 | 0.9 | **-28%** |
| All Defence Department contracts | 492.2 | 554.0 | +13% |

- **Defence is not one market.** In the US, missiles, ships and radar are rising. Ammunition is falling.
- **Shipbuilding** now has two strong streams, government contracts and orders. Both are government money, so it joins the "one chain of money" group.

**A warning on the start-ups.** Direct US contracts with activity since July 2025, six largest per firm added up: Neros about $22m, Muon about $14m, Vannevar about $13m, CHAOS about $1.7m, True Anomaly about $0.1m. CHAOS and True Anomaly have raised about $1bn or more each. Secret work, prototype agreements and work under larger contractors do not show here, so the true totals are higher. Still, investors, not customers, pay most of these salaries [G].

## 4. Still closed
- **US visa wage files:** the Labor Department's site refused the script, so they were not used.
- **Ashby and Lever job boards**, so Heron Power, Form Energy, Northwood and Saronic rest on search summaries.
- **House filings and the Federal Register** opened but were not used. Politicians' trades score nothing here, and nothing in the answer depends on them.
