# Batch 6. Which markets is money reaching now?

Written 2027-01-01. Scores follow `METHOD.md`, fixed before the search. Data: `streams/markets.csv`. Detail and sources: batches 01 to 05 and `tests/RESULTS.md`.

**Read this first.** "Rising" means money is arriving now. It does not mean the market will do well. In my own test on about 100 US industries, a jump in capital spending did **not** reliably point to faster sales growth over the next two years.

V = venture money, C = company spending, G = government money, O = customer orders. 2 = committed money up 15% or more, 1 = slower or only promised, 0 = flat or falling, ? = not found. A market needs a 2 in at least two columns, from different payers. I = institutions, shown only.

## Ten markets that qualify

| Market | V | C | G | O | Score | I | Leans on AI? | What would stop it | Early warning |
|---|---|---|---|---|---|---|---|---|---|
| Drug manufacturing and sterile filling | 2 | 2 | 1 | 2 | **7** | 0 | Low | New plants all finish at once | Orders at filling-machine makers |
| Defence electronics, munitions, drones | 2 | 1 | 2 | 2 | **7** | 2 | Low | Budgets fail to pass | US full-year budget by 19 March 2027 |
| Advanced packaging and chip equipment | 2 | 2 | 1 | 2 | **7** | ? | High | Cloud firms cut spending | Their quarterly guidance |
| Data-centre power and cooling trades | 2 | 2 | 1 | 2 | **7** | 1 | High | Same | Same; cancelled sites |
| Photonics and optical links | 2 | 2 | ? | 2 | **6** | ? | High | Same | Same |
| Power grid equipment and building | 1 | 2 | 1 | 2 | **6** | 2 | Part | Regulators refuse price rises | Orders at Pfisterer and NKT, which already slipped |
| Space launch and satellites | 2 | ? | 1 | 2 | **5** | ? | Part | A few rich backers or one state buyer pull out | Launch failures; US budget |
| Energy storage | 2 | 0 | ? | 2 | **4** | ? | Part | Cheaper Chinese cells, tariffs | Fluence orders; battery plant closures |
| Gas turbines and large engines | ? | 2 | ? | 2 | **4** | ? | Part | Buyers give up their slots | Cancellations, deposits |
| Aircraft engines and repair | ? | 2 | ? | 2 | **4** | ? | Low | Older aircraft retire | Service orders growing under 10% |

Scores with "?" are floors. A missing figure is not a zero, so do not read 4 as clearly worse than 7.

**How strong is each case?** [G]

| Strength | Markets | Why |
|---|---|---|
| Firmer | Defence, grid, chip equipment | Several firms, several countries, some data opened |
| Middling | Photonics, data-centre trades, turbines, aircraft engines | Solid filed data, but few firms or takeovers included |
| Thin | Space, storage, drug manufacturing | Space orders rest on Rocket Lab, storage orders on Fluence. Drug plant spending is +17% with Eli Lilly and +3% without |

**Not ten separate bets.** Chip equipment, photonics and data-centre trades are one bet on AI spending. Grid, turbines and storage lean on it in part. Defence and much of space rest on government budgets. Only drug manufacturing and aircraft engines stand mostly alone.

## Judgement calls I made
1. **Grid, C raised from 1 to 2.** The capex researcher gave 1, because the world figure is an estimate. Filed data for 46 US electric utilities show $67.5bn in nine months, up 19%. Some parents and subsidiaries are both counted, which affects the total more than the growth.
2. **Defence orders are not a separate payer.** They mostly repeat government money. Defence qualifies on V and G.
3. **Data-centre trades, C = 2** uses what their customers spend.
4. **Drug manufacturing, V = 2** is money for developing drugs, one step before making them.

## Near misses: one strong stream only

| Market | V | C | G | O | Missing proof |
|---|---|---|---|---|---|
| Mining and ore processing | 1 | 1 | 1 | 2 | Listed US miners' capex rose 77%, but that is five firms. The top 20 worldwide: +4% |
| Shipbuilding and sea drones | 1 | ? | 1 | 2 | Venture growth not found |
| Nuclear fission and fuel | 2 | ? | 1 | 1 | Firm orders. Much talk, thin contracts |
| Water works | ? | 2 | 1 | 1 | US public money is flat and at risk |
| Medical laboratories | 1 | 2 | ? | ? | Little noticed. Eight US firms: capex +23%; sales +19% at the middle firm |
| Cybersecurity, quantum, robotics, insurance software | 2 | ? | 0-? | 0-? | Venture money only |
| Liquefied gas plants, food plants | 0-? | 0 | ? | 2 | Orders up, buyers' own spending down |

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
