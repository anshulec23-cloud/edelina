# Batch 6. Which markets is money reaching now?

Written 2027-01-01, **rewritten the same day after the attack** (`../attack/ATTACK-markets.md`). The first version listed ten markets. Git history keeps it. Data: `streams/markets.csv`. Sources: batches 01 to 05 and `tests/RESULTS.md`.

**Read this first.** "Rising" means money is arriving now. It does not mean the market will do well.
- In my test on about 100 US industries, a jump in capital spending pointed weakly at best to faster sales later, and no better than past sales growth did.
- An industry whose capital spending jumped 15% or more did it again the next year only **35%** of the time. Any year's chance is 29%.

V = venture money, C = company spending, G = government money, O = customer orders. 2 = committed money up 15% or more, 1 = slower, only promised, or one firm's doing, 0 = flat or falling, ? = not found. A market needs a 2 in two columns **from different payers**.

## Eight markets that qualify
| Market | V | C | G | O | Score | Two payers | Leans on AI? | What would stop it | Weak point |
|---|---|---|---|---|---|---|---|---|---|
| Defence electronics, munitions, drones | 2 | 1 | 2 | 2 | **7** | Investors, governments | Low | Budgets fail to pass | Not one market: US contracts for missiles rose 44% and radar 28%, but ammunition **fell** 8% |
| Advanced packaging and chip equipment | 2 | 2 | 1 | 2 | **7** | Investors, chip makers | High | Cloud firms cut spending | Few big customers |
| Photonics and optical links | 2 | 2 | ? | 2 | **6** | Investors, makers | High | Same | 51% of its venture money is AI-linked |
| Space launch and satellites | 2 | ? | 1 | 2 | **5** | Investors, customers | Part | A few backers or one state buyer pull out | Orders rest mainly on Rocket Lab |
| Energy storage | 2 | 0 | ? | 2 | **4** | Investors, battery buyers | Part | Cheaper Chinese cells, tariffs | Venture growth is +93%, but about +10% without three deals |
| Gas turbines and large engines | ? | 2 | ? | 2 | **4** | Makers, power buyers | Part | Buyers give up their slots | Spending figure is one whole firm, GE Vernova |
| Aircraft engines and repair | ? | 2 | ? | 2 | **4** | Makers, airlines | Low | Older aircraft retire | MTU's order book is flat |
| Circuit boards and contract electronics | ? | 2 | ? | 2 | **4** | Makers, customers | High | Cloud firms cut spending | Orders rest on one firm, TTM |

Scores with "?" are floors. Do not read 4 as clearly worse than 7.

## Three strong markets on one chain of money
Spending and orders are both high here, but the same customers pay both. That breaks the two-payer rule, so they are kept apart.

| Market | Evidence | Who pays |
|---|---|---|
| **Power grid equipment and building** | 29 regulated US utilities raised spending 16%, to $49.6bn in nine months, duplicates removed. Four builders' contracted work +78%, takeovers included | Utilities |
| **Shipbuilding and sea drones** | US shipbuilding contracts +33% in the year to September 2026; shipyards' orders are up too (`08-source-check.md`) | Governments |
| **Data-centre power and cooling trades** | Five cloud firms about doubled spending. Four trades firms' contracted work +58% | Data-centre owners |

The utility figure includes power plants. Duke, Southern, NextEra and other large ones are missing, because the official data service has no nine-month figure for them. A forecast reported in the trade press also points to about +17%.

**Few separate bets.** Chip equipment, photonics, circuit boards and data-centre trades are one bet on AI spending. Turbines, storage and grid lean on it in part. Defence and much of space rest on government budgets. Aircraft engines stand mostly alone.

## Warnings already seen in late 2026
| Market | What happened |
|---|---|
| Turbines | SoftBank gave up turbine reservations, mostly GE Vernova's, and booked a [$3.7bn charge](https://www.tomshardware.com/tech-industry/data-centers/softbank-loses-usd3-7-billion-on-canceled-ai-data-center-gas-turbine-orders-days-after-denying-elon-musks-claim-it-was-defaulting-company-kills-reserved-13-gigawatts-of-power-more-than-six-hoover-dams-worth-of-capacity) in November. Reports of the size run from about 4 to 13 gigawatts. GE Vernova said it made no difference. Of its 122 GW under contract, 58 GW are reservations that can be given up |
| AI building | One forecaster cut its 2027-30 spending forecast for smaller AI cloud firms [by about 40%](https://www.datacenterdynamics.com/en/news/bloomberg-intelligence-revises-neocloud-spending-forecasts-down-by-40/). The largest firms are still expected to spend more |
| Defence | Rheinmetall cut its 2026 sales forecast twice, to [€13.2bn](https://defence-industry.eu/rheinmetall-cuts-2026-sales-forecast-to-e13-2-billion-after-project-and-ammunition-delays/), then [cut its 2030 target](https://thedefensepost.com/2026/11/28/rheinmetall-cuts-2030-target/) on 27 November. Its order book still rose 38% |
| Space | Rocket Lab's new Neutron rocket slipped to 2027 at the earliest |
| Grid | Orders slipped at Pfisterer and NKT |

## Near misses: one strong stream only
| Market | V | C | G | O | Missing proof |
|---|---|---|---|---|---|
| Drug manufacturing and sterile filling | ? | 1 | 1 | 1 | **Was ranked first, wrongly.** SKAN's order book is up 14.5% on the year; the 28% first used covered six months. Spending is +17%, but +3% without Lilly |
| Mining and ore processing | 1 | 1 | 1 | 2 | Top 20 miners worldwide: spending +4% |
| Nuclear fission and fuel | 2 | ? | 1 | 1 | Firm orders |
| Gas pipelines and compression | ? | 2 | ? | ? | Spending +22%; orders not checked |
| Water works | ? | 2 | 1 | 1 | US public money is flat and at risk |
| Medical laboratories | 1 | 2 | ? | ? | Little noticed. Eight US firms: spending +23% |
| Cybersecurity, quantum, robotics, insurance software, fusion, self-driving, construction machines | 2 | ? | 0-? | 0-? | Venture money only |
| Liquefied gas plants, food plants, subsea cables | 0-? | 0-? | ? | 2 | Orders only |

## Money is leaving
Farm technology, smart-grid software, education software, medical devices, crypto, property technology, carbon removal, battery factories, chemicals, steel, long-distance trucking, clothing, hotels, US transport grants, US basic research grants, US civilian cyber, software buyouts, Saudi state building.

## What politicians' and insiders' filings add
**Nothing useful for choosing a market.** Congress bought and sold in near-equal numbers. Members traded in what their committees oversee about as often as chance. Lobbying grew 2% and mostly shows who wants something.

## The line for "pays very well"
Twice the average full-time wage. Shown in local money, before tax.

| Country | Average used | Line | Source and quality |
|---|---|---|---|
| EU countries | Eurostat, 2025 (Germany €56,360; France €44,734; Denmark €73,500; Sweden €49,622) | Double | [Eurostat nama_10_fte](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10_fte?format=JSON&unit=EUR&sinceTimePeriod=2023), 6 Nov 2026, `full` |
| United States | $86,977, 2025 | $174,000 | OECD figure on [RemoteLaws](https://remotelaws.com/statistics/average-salary-by-country/), Dec 2026, `search`, second-hand |
| United Kingdom | £44,650, 2024 | £90,000 | Same; rounded up for one year's growth in part |
| Japan | ¥5.59m, regular staff, 2025 | **¥11.2m** (was ¥9.7m) | [Tax agency survey](https://www.nta.go.jp/information/release/kokuzeicho/2026/minkan_2026/pdf/01.pdf), Sept 2026, `search`. Corrected after the attack: the first figure, ¥4.87m, included part-timers |
| South Korea | ₩50.61m, 2025 | ₩101m | [Employers' federation via Asia Economy](https://www.asiae.co.kr/en/article/2026032214513957097), Mar 2026, `search` |
| Taiwan | NT$760,632, 2025 | NT$1.52m | [Statistics office via Focus Taiwan](https://focustaiwan.tw/business/202602110021), 2026, `search` |
| Switzerland | about CHF 97,000, 2025 | CHF 190,000 | [The Local](https://thelocal.ch/20261207/its-official-wages-in-switzerland-are-the-highest-in-europe), 7 Dec 2026, `search`. The official median is CHF 87,000 |

A Japanese firm at its line pays far less in dollars than a US firm at its line. The test is about standing within a country.
