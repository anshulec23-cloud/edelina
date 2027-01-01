# Attack on the market list, 2027-01-01

Written by an agent that did none of the work. Scripts rerun on the raw SEC data; about 45 web searches (`search` = summary only, page not opened). [F] fact, [E] my sum, [G] judgement. Experiments were run outside the repo.

## Verdict
- "Not shown" survives every setup I tried. But the test is too weak to have found a modest link, and the write-up undersells that.
- **The rule "two different payers" is applied to defence and then dropped for three other markets.** Applied evenly, **grid** and **drug manufacturing** leave the list, and **data-centre trades** stays only through a stretch.
- The grid override ("46 US electric utilities, +19%") rests on a mislabelled, double-counted sample that is missing most of the largest utilities. The direction holds.
- Batch 6 misses the biggest late-2026 news: SoftBank's turbine cancellation, the neocloud forecast cut, and Rheinmetall's second sales cut.

## Severe

**S1. Same money counted twice.** `06-markets.md`: "A market needs a 2 in at least two columns, **from different payers**." Call 2 says "Defence orders are not a separate payer. They mostly repeat government money." The same logic is not applied here:

| Market | Lead's pair | Who really pays | Fair result |
|---|---|---|---|
| Power grid | C+O | C = utilities' spending. O = Quanta, MasTec, MYR, Primoris orders, mostly from utilities. One payer | V 1, G 1. **Fails** |
| Drug manufacturing | C+O | C = drug makers' plants. O = filling machines bought by drug makers. One payer | See S2. **Fails** |
| Data-centre trades | C+O | C = five cloud firms. O = trades' orders from data-centre owners. One chain | Only V (low-carbon data centres) + C is left, and V is also customers' money. **Conditional** |
| Chip equipment | C+O | SEMI billings are chip makers' spending, Besi orders come from chip makers | Passes on **V+C** instead |
| Turbines; aircraft engines | C+O | C = the maker's own factories. O = its customers | Two payers. **Pass** |
| Photonics, storage, space, defence | V+C, V+O, V+O, V+G | Different payers | **Pass** |

*Fix:* add a `payer_C` and `payer_O` column to `markets.csv`. Change qualifying pairs: chip equipment to V+C. Move drug manufacturing to near misses. For grid, either move it to near misses or write openly: "Kept by exception: one payer (utilities), seen in both spending and orders." Mark data-centre trades "one chain of money". Record it in METHOD.md under Departures. Batch 7 company work can stay, labelled accordingly.

**S2. Drug manufacturing does not earn O = 2, and its C is one firm.** Quoted: "O SKAN +28% since December". That is six months, against a year-end base. METHOD requires "on a year earlier".
- SKAN backlog was CHF 386.4m on 30 June 2025 ([filing](https://cdn.financialreports.eu/financialreports/media/filings/1032/2025/RNS/1032_rns_2025-08-19_eb99b977-398a-4243-8d14-cb0511d1e2f0.pdf), Aug 2025) and 442.3m on 30 June 2026 ([release](https://www.ad-hoc-news.de/boerse/news/ad-hoc-mitteilungen/skan-ag-ch0013396012/69961867), Aug 2026). That is **+14.5%** [E], grade 1. First-half order intake was +16.3%, so it is a borderline case.
- A direct rival points down. Stevanato's engineering arm: revenue -12% in Q3 2026 and orders below target ([summary of release](https://finviz.com/news/414009/stevanato-group-delivers-8-revenue-growth-for-the-third-quarter-of-fiscal-2026), Nov 2026). Syntegon's book-to-bill slipped from 1.17 to 1.09.
- C: 34 firms +17.4%, but +2.5% without Lilly, and the middle firm is down 0.9%. Lilly also halved its $2.5bn German plant ([Fierce](https://www.fiercepharma.com/pharma/lilly-boehringer-plan-slash-investment-germany-report), Jun 2026).
- V: money for early drug development does not build filling plants.

*Fix:* O = 1, V = ?, score "7" goes. It is currently ranked first in the table; it is the weakest of the ten.

**S3. The grid override is mislabelled.** Quoted: "46 US electric utilities show $67.5bn in nine months, up 19%." The arithmetic reproduces (+18.6%). The label is wrong:
- **Double counted:** Xcel plus its four subsidiaries ($8.8bn in 2026), Clearway twice, DPL and its subsidiary Dayton.
- **Not grid utilities:** Constellation, Vistra, NRG, Talen, Ormat, XPLR, Clearway, MN8, Greenbacker, Hallador (coal), Oklo (a reactor start-up, $6m to $281m).
- **Missing:** the SEC service holds no nine-month 2026 figure for Duke, Southern, Exelon, Entergy, AEP, FirstEnergy, PPL, Evergy and others. Seventeen missing firms in these two codes spent about $74bn in 2025. NextEra, Dominion, DTE and CMS are also absent. So the sample leaves out most of the big names.
- Spending includes power plants, not only grid.

| Cut | Firms | 2026 | Growth |
|---|---|---|---|
| As published | 46 | $67.5bn | +18.6% |
| Duplicates removed | 39 | $57.5bn | +17.4% |
| Also without merchant generators and start-ups | 28 | $49.2bn | **+15.7%** |
| Same, without TVA | 27 | $46.3bn | +18.5% |
| 16 large utilities, none of them in the sample, **first quarter only** | 16 | $28.0bn | +17.4% |

Outside check: a [trade report](https://www.environmentenergyleader.com/articles/45141-utility-investment-is-rising-faster-than-cost-recovery) says the industry body expects $238.8bn in 2026 after $204.1bn, +17% (`search`, forecast). So **C = 2 survives, narrowly**. *Fix:* replace the sentence with "28 regulated US utilities, duplicates removed: $49bn, +16%. Duke, Southern, NextEra and other large ones have no nine-month data in the SEC service. Includes power plants." Call 1's "affects the total more than the growth" is true (1 point), so keep it.

**S4. The warnings listed as future have already fired.** `06-markets.md` gives turbines "Cancellations, deposits" as an early warning, without saying it has already happened.
- SoftBank cancelled turbine reservations, mostly GE Vernova's, and booked a **$3.7bn** charge, November 2026. Reports differ on size, from about 4 GW to 13 GW ([Tom's Hardware](https://www.tomshardware.com/tech-industry/data-centers/softbank-loses-usd3-7-billion-on-canceled-ai-data-center-gas-turbine-orders-days-after-denying-elon-musks-claim-it-was-defaulting-company-kills-reserved-13-gigawatts-of-power-more-than-six-hoover-dams-worth-of-capacity); [TIKR](https://www.tikr.com/blog/softbank-takes-a-3-7-billion-hit-to-cancel-13-gw-of-turbines-testing-ge-vernova)). GE Vernova says no impact.
- Bloomberg Intelligence cut its 2027-30 forecast for smaller AI cloud firms by about 40%, to $754.8bn, citing finance, permits and building delays ([DCD](https://www.datacenterdynamics.com/en/news/bloomberg-intelligence-revises-neocloud-spending-forecasts-down-by-40/), Dec 2026). One source puts cancelled data centres at $260bn in 2026; unconfirmed. The largest firms are still expected to spend more in 2027.
- Rheinmetall cut its 2026 sales forecast for the second time, to €13.2bn, on slipped orders ([Defence Industry Europe](https://defence-industry.eu/rheinmetall-cuts-2026-sales-forecast-to-e13-2-billion-after-project-and-ammunition-delays/), Nov 2026). Its backlog still rose 38%. Budget is not the same as orders placed.
- Rocket Lab closed its $8bn purchase of Iridium on 17 December 2026 ([Breaking Defense](https://breakingdefense.com/2026/12/rocket-lab-wraps-up-iridium-buy-solidifying-vertical-integration-push/)), and its Neutron rocket has slipped to 2027 at the earliest.

*Fix:* add a "Warnings already seen" section with these four.

## Medium

**M1. "Not shown" is right, and the test had little power.** I simulated the lead's rule (p < 0.05 in both sets of six windows, yearly spread 0.15). A true link of 0.10 would pass **7%** of the time, 0.15 about 26%, 0.20 about 55%. *Fix:* put this beside the ranges in RESULTS.md.

What other setups show (rank correlation, mean of all windows):

| Setup | Raw | After past sales growth |
|---|---|---|
| Lead's base | +0.05 | +0.05 |
| Same tag in both years (removes accounting-tag switches) | +0.05 | +0.04 |
| 2-digit / 4-digit industries | +0.09 / +0.08 | +0.06 / +0.07 |
| 3-year signal and outcome | +0.16 | +0.14 |
| Capex/sales level; change in it | +0.01; +0.06 | 0.00; +0.07 |
| No oil, metals, utilities, pipelines | +0.09 | +0.04 |
| Same, pandemic windows dropped | +0.16 | +0.05 |
| Same, middle firm | **+0.22** (sets: p 0.10, p 0.02) | +0.10 (p 0.42, p 0.26) |
| Pooled, no price-driven, no pandemic | +0.15 (95%: 0.05 to 0.25) | +0.03 (-0.10 to 0.16) |
| Single firms, not industries | +0.11 | +0.04 |

None passes the rule. I tried over 50 cuts, so a few low p-values are expected by chance. Fair reading [G]: **outside commodities and the pandemic there is a weak positive link, and most of it is fast growers staying fast.** Capital spending adds little. *Fix:* add that sentence. Change "did not reliably point" in batch 6 to "pointed weakly at best, and no better than past sales growth".

**M2. How long do booms last? Not tested, and it matters more.** I checked 1,563 industry-years from 2011 to 2025: after a year with capex up 15% or more, the next year was again up 15% or more only **35%** of the time (29% for any year), and up at all 67%. *Fix:* add to batch 6: "A grade 2 in C repeats about one year in three."

**M3. Blue Origin's $10bn is counted early and twice.** It is 48% of Seraphim's Q3 space total and 26% of PitchBook's Q3 defence total. The company announced the close on **7 December 2026** ([Satellite Today](https://www.satellitetoday.com/finance/2026/12/07/blue-origin-raises-outside-capital-for-first-time-in-10b-raise/)). METHOD counts closed rounds only. Without it, nine-month defence is about $67.5bn against $56.7bn for all of 2025, **+19%** and not +37% [E]. A second report gives [$67.4bn against $56.6bn](https://www.zawya.com/en/insights/us-defense-tech-boom-heads-for-shakeout-as-startups-fight-for-pentagon-dollars-2857065). Grade 2 holds for both markets; Dealroom's capped figures (2.2x, 2.6x) do not include it. *Fix:* use +19% and the capped ratios in `markets.csv`.

**M4. Uneven strictness.** Grid's C was raised on a US sample although the world figure is an estimate. Mining's C stays 1 although US miners rose 77%, because the world top 20 rose 4%. Both may be right, but the rule is not stated. Also, the five "metal miners" are not miners at large: three are lithium and rare-earth developers, and Freeport is missing for the same data reason as Duke. *Fix:* state one rule: "US data can raise a grade only where no measured world figure disagrees." Drop "Metal mining (5 firms)" from the headline table or name the firms.

**M5. Turbines: whole-firm numbers.** GE Vernova's $196.7bn and its capex cover grid gear and wind too, and about $5bn of backlog came with Prolec. Better proof exists: Power orders +178% in Q3, without acquisitions, and 122 GW under contract ([GE Vernova](https://www.gevernova.com/news/ge-vernova-reports-strong-third-quarter-2026-financial-performance), Oct 2026). Only 64 GW is firm; 58 GW is reservations that can be given up. *Fix:* quote these. O = 2 is then firm. C = 2 is one firm, unsplit.

**M6. Missing markets under the lead's own rules.**
- **Circuit boards and contract electronics.** Top of the D1 table and never scored. C: +50% without the largest firm. O: TTM's book-to-bill was 2.13 and its 90-day backlog $1.3bn against $0.61bn ([summary](https://quartr.com/events/ttm-technologies-inc-ttmi-q3-2026_ozXa5Tgh), Oct 2026). Two payers, so it **qualifies** on C+O. AI: high.
- **Gas pipelines and compression.** C +21.5%, middle firm +31%. Orders not checked; a near miss to list. AI: part.
- Graded in the stream files but absent from `markets.csv`: fusion (V 2), self-driving (V 2), construction machines (V 2), subsea cables (O 2), rail. *Fix:* add as near misses.

## Minor

- **m1.** RESULTS.md: "The pandemic falls inside four of the twelve windows." Signal years 2018 to 2023 all use 2020 or 2021 data, so it is **six**. Fix the number.
- **m2.** `sales_2026q3.csv` is stale: a rerun gives other figures (refining +59%, not +57%; 45 oil producers, not 26). The fix for five missing tags changed the company list. Rerun and update D2. `capex_test_output.txt` is also old, but RESULTS.md says so.
- **m3.** D1 double counts Norwegian Cruise, Plains, Restaurant Brands, Park-Ohio and Clearway through twin filers, plus subsidiaries. Small for the total. About 150 firms with $174bn of 2025 capex have no usable 2026 figure, including Exxon and Duke. Say so under "1,384 firms".
- **m4.** Space O rests on Rocket Lab, +226%. Firefly adds support: backlog about $1.7bn against $1.3bn, about +30% [E] ([release](https://greenstocknews.com/news/nasdaq/fly/firefly-aerospace-announces-third-quarter-2026-financial-results-with-record-backlog-of-1-7-billion)). Viasat and Planet rose under 8%. Name all four.
- **m5.** Storage O rests on Fluence, which lost $274m with a 2.8% gross margin. Better proof: US utility-scale batteries rose 48.6% in the year to September 2026 ([pv magazine on EIA data](https://www.pv-magazine.com/?p=75926)). Add it. Mercom says three deals made up 43% of the venture money, so "without the top, +37%" is too kind: about **+10%** [E].
- **m6.** Ciena's own backlog is $10.9bn, more than double. The $4.1bn figure is the accounting measure. Say which.
- **m7. AI labels.** Mostly honest. Turbines "part" fits: about 20% of demand is data centres. Storage "part" fits: 10% of Fluence's backlog. Photonics "high" only just passes at 51% of its venture money. Two clashes with `V.csv`: fission is "high" there and "part" here; defence is "part" there and "low" here. Explain or align. Rule 5 still holds on a strict list: three or four of eight or nine are high.

## The four judgement calls

| Call | Fair? |
|---|---|
| 1. Grid C to 2 | Grade yes, evidence no (S3). The qualifying pair fails (S1) |
| 2. Defence orders not a separate payer | Yes, and it should bind everyone |
| 3. Data-centre C = customers' spending | Only if O is then not counted as a second payer |
| 4. Drug development as V = 2 | No. Use "?" |

**Fair list [G]:** chip equipment, photonics, defence, space, storage, turbines, aircraft engines, **plus** circuit boards. Data-centre trades conditional. Grid by stated exception or near miss. Drug manufacturing out.

## Fact checks that held (different source, `search`)
SEMI billings $48.84bn, +45%. Besi orders €342.6m, +96.1%. Coherent capex $776m against $104m; the $556m in batch 2 is the quarter before, so that "conflict" is solved. Quanta $41.8bn, and its filing says acquisitions played the lesser part this year. Comfort Systems $17.8bn; +85% without acquisitions. Fluence $8.9bn, +68%. Rocket Lab $3.57bn. Mercom $5.4bn against $2.8bn. Dealroom photonics $7.1bn (no second tracker found). Dealroom space and defence ratios (one second-hand page). German budget €139.4bn against €108.2bn. J.P. Morgan $23.9bn (the +34% base not confirmed). Amkor's direction: full-year capex about $2.5bn. MTU supports aircraft engines: capex +37% in H1, repair sales +19% in nine months, though its backlog is flat.
**Not confirmed elsewhere:** Lilly's $8.4bn, GE Aerospace's +19% and GE Vernova's +136% capex, and the US defence orders total. These rest on official data the lead opened. Other rows were not checked.

## Predictions to log (odds are mine, [G])

| # | Claim and check date | Odds | Base rate |
|---|---|---|---|
| 1 | SEMI: Q1 2027 equipment billings up 15% or more on a year earlier (June 2027) | 88% | Q3 2026 was +45%; three record quarters in a row |
| 2 | Quanta's contracted work on 31 Mar 2027 is above $41.8bn (May 2027) | 88% | It rose in all eight quarters since Sep 2024 |
| 3 | GE Vernova reports 130 GW or more of gas contracts at end-2026 (late Jan 2027) | 85% | Own target; 122 GW in September, +6 GW last quarter |
| 4 | A full-year US defence spending act is law by 19 Mar 2027 | 30% | From memory: about 3 of 9 years that began January without one |
| 5 | SKAN backlog on 30 Jun 2027 above CHF 442.3m (Aug 2027) | 60% | Thin: one yearly comparison seen, up |
| 6 | Rocket Lab's Neutron has lifted off by 31 Dec 2027 | 35% | New rockets usually slip; this one has several times |
| 7 | US electric capex (code 491, same firms) is up 15% or more in 2027 (April 2028) | 30% | 35% after a boom year; code 491 did it in 2 of 15 years |
| 8 | Of the C = 2 markets, fewer than half still show +15% in nine-month 2027 data (Nov 2027) | 60% | 35% repeat rate, raised for AI demand |
