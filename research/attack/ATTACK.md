# Attack on batches 01-05, 07, 08 and the signal tests

Checked 2027-01-01 by an agent that did none of the original work. Labels: [F] fact, [E] my estimate, [G] my judgement. `full` = I opened the page or data. `search` = I saw a search summary only, so it is weaker. Links without a mark are `search`.

**Overall.** The code reruns exactly and most numbers survive. The weak points are labels ("Works" is used too freely), a few stale figures, missing late-2026 news, and predictions whose odds are off or whose answer is already mostly known.

Severity: **Critical** = a reader would take away something false or unsupported as a headline. **Major** = changes a verdict, a probability or an action. **Minor** = wording or precision.

## 1. Issues

### Critical

**A1. The NANC lead is stale.** `05-disclosures.md`, section on live funds.
- Text: "NANC ... 22.94% a year | 20.22% | Ahead 2.7 points" and "NANC gained about 112% and GOP about 82%. Half in each gives 97%. The S&P 500 gave 96%".
- Evidence: the figures stop at 30 Sept 2026. The [issuer page](https://subversiveetfs.com/nanc/) shows +93.39% in total, 18.88% a year, to 30 Nov 2026. Yahoo showed NANC up about 5.0% for 2026 at 30 Dec, against about 7% for the S&P 500 with dividends. My estimate [E]: the lead is now about 1 point a year, not 2.7, and NANC trailed in 2026. The [GOP page](https://subversiveetfs.com/gop/) gives 74.70% to 31 Oct, though a second table on it still shows September's 82.07%.
- Fix: add to the table row: "Ahead 2.7 points to 30 Sept 2026; **lead fell to roughly 1 point by year-end [E]**". Replace bullet 1 with: "To 30 September, NANC gained about 112%, GOP about 82% and the S&P 500 about 96%. By 30 November NANC was down to 93%. The lead was mostly gone within three months, which is what noise looks like."

**A2. "Works" is given to signals that miss METHOD.md's own definition.** METHOD requires all of: out of sample, after costs where trading is involved, and more than one study or period. The full list is in section 5. The two worst are in `RESULTS.md`:
- T12: "**Works for research activity only.**" It failed the project's own harder check F4 (p = 0.08, three windows). The outcome of one window is the signal of the next, so four windows are really about two. A t-test on four such points is not valid. Meanwhile T5, which passed its check F1, is called "Weak". The standard is inconsistent.
- T6: "**Works as a tendency.**" It uses spot prices nobody can trade, with no costs. Several series are near copies (three crude oils, four rices, three teas). Some barely move: phosphate rock was unchanged in 76% of months and potash in 69% [F, my count, `full`].
- Fix T12: "**Weak to promising.** Hot fields tended to stay hot within overlapping four-year windows, but the result is not clear once a gap is added."
- Fix T6: "**Real pattern in spot prices; not shown to be tradable.** Weak under METHOD.md." Remove both from any "what works" list in REPORT.md.

### Major

**A3. Nvidia's leadership crisis is missing.** `02` and `04` (row "Nvidia ... $115.8bn, +103%").
- Evidence: the chief executive [resigned on 12 Nov 2026](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition) and was [reinstated on 23 Nov](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director). The quarterly filing was late and disclosed weak internal controls, with no misstatement reported (`search`). Batch 04 uses these results without a warning.
- Fix, add to `04`: "Nvidia's chief executive resigned on 12 November and was reinstated on 23 November. Its quarterly filing was late and reported control weaknesses [F, `search`]. Treat its figures as reported, not as settled."

**A4. New AI-chip export law is missing.** `01`, `02`, `04`.
- Evidence: Congress passed the Export Controls Modernization Act in December; the House vote was [331-0](https://www.cnbc.com/2026/12/21/house-ai-chip-export-control-nvidia.html). It reportedly bans the most advanced AI chips to China for at least 18 months. Reports say it becomes law without the president's signature. I did not find an official record of enactment.
- Fix, add to `01` "Still open" and `04` early signals: "A December 2026 law would bar the most advanced AI chips from China for at least 18 months. Enactment not confirmed here."

**A5. Copper tariff is missing.** `01` trade section and `02` copper row ("$13,109/t in November").
- Evidence: a 15% US tariff on refined copper from 1 Jan 2027, rising to 30% in 2028, [announced 31 Dec](https://www.cbc.ca/news/business/trump-us-copper-tariff-9.7477981). US futures jumped about 10%, London about 2%.
- Fix, add to the copper row: "A 15% US tariff on refined copper starts 1 January 2027 (30% in 2028), so US and world prices now differ." Add it to "Still open" in `01`.

**A6. The memory-price forecast has been replaced.** `02` #3 ("the Q1 forecast is still +3-8%") and `04` early signal 3 ("TrendForce sees DRAM contract prices rising only 3-8% in Q1 2027").
- Evidence: TrendForce's [31 Dec report](https://www.trendforce.com/research/download/RP261231CP) cut this to flat or slightly up, and says spot prices are now generally below contract.
- Fix both: "TrendForce cut its Q1 2027 forecast from +3-8% (29 Dec) to flat or slightly up (31 Dec)." Raise `02` #3 from 55% to 68%.

**A7. `08` route 6 (robotics) is closed to new entrants.**
- Text: "Phase 1 appears finished; later phases 'details TBA Jan-May 2027'" with "[E] ~14% top-5 of 35 teams".
- Evidence: the [organiser's page](https://emprise.cs.cornell.edu/phyrc/challenge-2027/) says registration closed 15 Oct 2026, Phase 1 ended 15 Dec, and Phase 2 is by invitation for the best Phase 1 teams. It counts 138 registered teams, so five of those is 3.6%, not 14%.
- Fix: "**Closed for 2027.** Registration ended 15 October 2026 and the real-robot phase is invitation only. Five of 138 registered teams is 3.6%; 35 is the winner's own count." Move it out of the top six.

**A8. `08` misreads the energy contest it relies on.** Route 1.
- Text: "HEFTcom's provided benchmark was beaten by 24 of 170 registrants" and "HEFTcom teams died from attrition, not from bad models".
- Evidence ([paper](https://arxiv.org/abs/2507.01579), `full`): 24 is the number of teams that *finished*. In its results table 48 teams scored better than the benchmark, including 22 of the 24 finishers; missed days were filled with the benchmark itself. The paper says most dropped out "typically after a poor performance during the early stages". That is the opposite of the file's claim.
- Fix: "22 of the 24 teams that finished beat the provided benchmark, but only 24 of 170+ registered teams finished. Most dropouts left after poor early scores." The 30-50% guess may stand for people who finish. For everyone who starts, use 10-20% [G].

**A9. `08` P4 compares two different things.**
- Text: "more models beating climatology than the DJF 2025 period's 18 eligible models did".
- Evidence: 18 models were *eligible for scoring*. The organiser's slides say [7 teams were above climatology](https://aiweatherquest.ecmwf.int/wp-content/uploads/2026/03/DJF-Awards-presentation.pdf). The contest also moved to a new framework after August 2026.
- Fix: "more than 7 teams above climatology in the DJF 2026-27 period, on the organiser's own count. Void if the scoring method changes."

**A10. SK hynix pay, `07` P1: 80% is too high.**
- Evidence: average pay was 144m won in H1 2026, which already includes the February bonus the file gives as its reason. Passing 240m needs 96m more in H2; H2 2025 was about 112m [E, 185m less 73m]. That is likely but not safe, because headcount is growing and the 2026 profit share is paid in early 2027.
- Fix: "60%. H1 2026 was 144m won, bonus included. The year is over, so this is an unknown fact rather than a forecast."

**A11. Rate prediction `01` M1 uses old pricing.** "in late November markets priced close to 4.5%".
- Evidence: by end-December futures pointed to about 4.7-4.8% for late 2027, and a January rise alone (85-88% priced) reaches the 4.50% line.
- Fix: 68% to 80%, with that reason.

**A12. Too many predictions are one bet, or nearly decided.**
- One bet on the AI and memory boom: `04` #1, #3, #6; `02` #3, #6; `07` P1, P2; partly `03` S1, S4.
- One bet on war and oil: `01` M3, M6; `02` #2, #5.
- One bet on rates: `01` M1, M6; `04` #5.
- Answer already fixed or mostly fixed: `02` #1, `07` P1, P2, P4.
- Fix: group them under those headings in REPORT.md, say "if one fails, expect the others to fail", and score the nearly decided ones separately.

**A13. Some odds are off by 7 points or more.** See section 4: `02` #1, #3, #5, #6; `03` S4, S5, S6; `04` #1; `05` #6; `07` P1; `01` M1.

**A14. "Such rates move slowly" is wrong.** `04` #5.
- Evidence: the Fitch rate was about 6.0% in April, 5.2% in July-August, 6.2% in October and 5.8% in November 2026.
- Fix: "It moved between about 5.2% and 6.2% within 2026." Use 55%.

**A15. T4 is not comparing raw returns.** `RESULTS.md`: "raw return lower: 5.7% against 6.3% a year".
- Evidence: both figures are returns *above the 10-year bond yield*. Total return was about 10.5% against 11.1% a year. The verdict also depends on setup: p is 0.03 with a 12-month average, 0.12 with a cost of 0.2% a switch, and 0.39 since 1990.
- Fix: "return above bonds lower: 5.7% against 6.3% a year (total about 10.5% against 11.1%). The result changes with small changes in setup."

**A16. A headline lesson overstates.** `RESULTS.md`: "Prices do not: big commodity rises tended to reverse."
- Evidence: after a 50% rise the middle 24-month change was only -4% (-1% since 2000). T6 shows lagging *other commodities*, not falling. At 12 months since 2000, boomed prices fell *less* often (38% against 43%).
- Fix: "Commodity prices do not: after big rises they tended to lag other commodities. Outright falls were only somewhat more common."

**A17. `08` overstates the Kaggle finding.** "scored signals are not [dying]" and "the first clean measurement: scored credentials held their informativeness".
- Evidence: the [abstract](https://arxiv.org/abs/2608.17111) (`full`) says *fresh* medals kept *most* of their value. It also reports a collapse in the value of one contest format's medals, about half of it caused by the platform phasing that format out.
- Fix: "fresh medals kept most of their value; medals in one contest format lost much of theirs."

**A18. Two verdicts clash across files.**
- Credit: `01` credit gap "Weak"; `04` credit plus asset boom "Works, best evidence here"; T8 "Fails". These measure different things. Fix, one line in REPORT.md: "Ordinary credit growth predicted nothing. Credit and asset prices booming *together* raised crisis odds in one study. Call that promising, not proven."
- Oil futures: `01` says "Fails"; `02` says futures are "Weak elsewhere", which includes energy. Fix: "Oil futures: fail against no change at most horizons."

**A19. Official-data predictions have no missing-data rule.** `01` M2, M5, M6. The 2025 shutdown left October 2025's household survey uncollected, and US funding again runs out in early 2027.
- Fix: "If a month is never published, judge on the months that are. Void if more than two are missing."

### Minor

| ID | Where | Problem | Fix |
|---|---|---|---|
| A20 | RESULTS T6 "about 25%" | This is in log points | "about 22%" |
| A21 | RESULTS T2 "17% better" | Fragile: changing the start year gives -28% to +44%, and 3 of 10 versions are negative. About 9 independent windows, so its p-value is not reliable | Add: "the size depends heavily on the start year" |
| A22 | `02` Test A | Chicken (2023) and potassium chloride (2021) use a later, revised series, so the Bank is judged on a price it was not forecasting | Drop both. Medians become 0.146 against 0.140; the verdict holds, but 2023 becomes a tie on average error |
| A23 | `04` #3 "80%" | The actual Q3 margin was 79.7%, so a 79.8% quarter would beat Q3 and still count as "below" | Use 79.7% |
| A24 | `01` Sahm "Also fired in 1976" | Disputed: the unrounded value did not trigger | "Arguably also in 1976" |
| A25 | `03` "against 211 in December 2021" | The US software peak was 233.8 on 28 Feb 2022 [F, `full`] | Quote the peak |
| A26 | `03` S1, S2 | Thresholds sit on today's values (81.95, 46.5) and Indeed revises its history | Judge both dates from one file version |
| A27 | `04` "IPO class gained only about 3-5%" | True from the offer price (4.9%). Buyers at the first-day close averaged [-11.6%](https://www.renaissancecapital.com/review/2026USReview_Press.pdf) | Add that figure; it is what most people could get |
| A28 | `08` Kaggle row | "~612 Competition Grandmasters" and "31 of 387" disagree | Say the two counts conflict |
| A29 | `08` arXiv "fell 13-18%", marked `full` abstract | The abstract gives no such number, and says authors probably shifted where they post | Mark the number `search` and add the second point |
| A30 | `08` Coursera row | Omits that the people studied were in developing countries without degrees | Add it |
| A31 | `08` route 7 base rate | Uses the top 2% cut, but the success test is "top decile" | "10% by construction, before the calibration test" |
| A32 | `08` route 3 "~10% by construction" | For two of five endpoints it is 8-10% for an average entrant, less for a beginner | "8-10% for an average entrant" |
| A33 | `08` P6 "Last three published" | Omits April 2025, which was [30%](https://cblquiz.web.app/blog/customs-broker-exam-pass-rate), exactly the failing line | Add it |
| A34 | `08` route 1 link | The benchmark reportedly moved to energybench.live on 19 Dec 2026. The competition has a waiting list and no fixed date | Update |
| A35 | `02` #6 | Management itself expects at least 130 GW at end-2026 and 150 GW at end-2027 | Cite it; 88% |
| A36 | `08` P2, P3 | The disproof test does not mirror the statement (P2 allows a slip to 30 April after saying 8 March; P3 says "pre-October terms", then "reopens") | Use one wording for both |

## 2. Fact checks against a different source

| # | Claim | Result | Source |
|---|---|---|---|
| 1 | Fed at 4.00-4.25% after a rise on 9 Dec | Confirmed | federalreserve.gov statement 9 Dec 2026 |
| 2 | Q3 2026 US GDP 4.3% | Confirmed | bea.gov, 23 Dec 2026 |
| 3 | Brent year-end $90.33 | Confirmed; others say about $90.1 | The National, 1 Jan 2027 |
| 4 | S&P 500 7,265.61, +6.14% | Confirmed | press, 31 Dec 2026 |
| 5 | Four-firm Q3 capex about $207bn | Sum is right; **no independent Q3 source found** | - |
| 6 | 2026 capex guidance $720-740bn | Confirmed ($720-745bn) | fool.com, 3 Aug 2026 |
| 7 | SK hynix Q3 margin | Confirmed, 79.7% | Korea Times, 28 Oct 2026 |
| 8 | Nvidia $115.8bn, +103% | Confirmed | jonpeddie.com |
| 9 | NANC and GOP returns | **Conflict**: stale (A1) | issuer pages |
| 10 | GURU well behind the index | Direction confirmed; exact rate not | Motley Fool |
| 11 | House vote on member trading ban | Confirmed, 296-126 | NBC stations |
| 12 | 125 IPOs, $230.3bn | Confirmed | ibtimes.com; Renaissance |
| 13 | IPO class 3-5% | Confirmed, 4.9% (see A27) | Renaissance, 18 Dec 2026 |
| 14 | Yield curve inverted without a recession | Confirmed: 10-year/3-month, 25 Oct 2022 to 13 Dec 2024 | U.S. Bank |
| 15 | Sahm fired in 1976 | **Conflict** (A24) | - |
| 16 | 5 of 153 recessions predicted by the April before | Confirmed | IMF WP/18/39, `full` |
| 17 | Sackett values .42/.40/.38/.33/.31/.31 | Confirmed, but the source is the follow-up paper's table | [Cambridge](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf) |
| 18 | Schmidt-Hunter .51 and .54 | Confirmed | [Criteria](https://www.criteriacorp.com/blog/updates-employee-selection-science) |
| 19 | Jane Street $9.38bn, $2.68m | Confirmed; all trace to one press report | qz.com |
| 20 | San Francisco pilots $576,600 | **Cannot confirm** beyond WorldAtlas | - |
| 21 | Quadrature £4.55m | **Cannot confirm** beyond one site | - |
| 22 | Job adverts: US +23%, Germany -18% | Confirmed by recomputing | Indeed file, `full` |
| 23 | Payrolls -6,000, unemployment 4.0% (Nov) | Confirmed | babypips, 4 Dec 2026 |
| 24 | Core PCE 3.4% | Confirmed | stockanalysis.com, 23 Dec 2026 |
| 25 | Bank of England hold, 5-4 | Confirmed | 17 Dec 2026 |
| 26 | EIA 2027 Brent $85 | Confirmed | eia.gov, Dec 2026 |
| 27 | Chip market $1.8tn, memory $1.02tn | Confirmed | anysilicon.com, 1 Dec 2026 |
| 28 | TrendForce +3-8% | **Superseded** (A6) | TrendForce, 31 Dec 2026 |
| 29 | Venture funding $159bn in Q3 | Confirmed | aiweekly.co |
| 30 | Marsh index, ninth fall | Confirmed | Insurance Journal, 21 Oct 2026 |
| 31 | Senior housing 90.4% | Confirmed; was [88.7%](https://www.nic.org/blog/independent-living-occupancy-rate-tops-90-in-3q-while-inventory-growth-sets-record-low/) a year earlier | seniorhousingnews.com |
| 32 | Battery packs $117 | Confirmed | electrive.com, 7 Dec 2026 |
| 33 | Computer science enrolment -12.4% | Confirmed | highereddive.com |
| 34 | S&P 2027 profit estimate $427.70 | Confirmed | FactSet, 4 Dec 2026 |
| 35 | FAA 2,235 hires, 2,300 goal | Confirmed | faa.gov |
| 36 | Trafigura $8.05bn payout | Confirmed | euronews.com, 8 Dec 2026 |
| 37 | BIS lending and credit-cost figures | Confirmed | BIS Quarterly Review, `full` |
| 38 | 13% of queued US power capacity built | Confirmed; the 17% for gas **not confirmed** | [Berkeley Lab](https://emp.lbl.gov/publications/queued-2026-edition-characteristics) |
| 39 | 13.7% of Congress reports late | **Cannot confirm** | - |
| 40 | Customs exam on 5 May 2027 | Confirmed; the 13% for Oct 2026 **not confirmed** | [cbp.gov](https://www.cbp.gov/trade/programs-administration/customs-brokers/license-examination-notice-examination) |

### Contest dates for `08` routes 1-6

| Route | Status on 1 Jan 2027 |
|---|---|
| 1 Energy | Benchmarks live. Foretec competition only "targeted for early 2027", with a [waiting list](https://foretec.be/). New web address (A34) |
| 2 Chip | [Confirmed](https://tinytapeout.com/chips/): closes 8 Mar 2027, chips about 12 Jul, shipping about 23 Aug. [Jane Street contest](https://blog.janestreet.com/protocol-emulator-asic-competition/) deadline 18 Jan confirmed, 17 days away |
| 3 Antibiotics | [Confirmed](https://fraserlab.com/2026/12/15/Phare-Bio-OpenADMET-Blind-Challenge/): open, closes March 2027, day not found |
| 4 AI red team | October round [ended about 2 Nov](https://fortune.com/2026/10/20/exclusive-ai-security-company-gray-swan-red-team-arena-contest-to-jailbreak-ai-agents/). No 2027 round found. Smaller ongoing challenges exist |
| 5 Security | Confirmed: curl ended 31 Jan 2026; Google [paused product reports](https://www.bleepingcomputer.com/news/google/google-halts-open-source-bug-bounty-program-amid-ai-spam-surge/) 1 Oct 2026, update due Q1 2027 |
| 6 Robotics | **Closed** (A7) |

Part B against Part A: routes 1 and 7 clash (A8, A31). Routes 8, 9, 11, 12 and 13 match or follow simply from the stated counts. Routes 2, 4, 5 and 10 have no matching row in Part A, so their odds are guesses. Part B itself says nothing links a contest result to getting hired. REPORT.md should repeat that beside the list.

## 3. Signal tests: reruns and other setups

All scripts rerun and `results.csv` is identical. Follow-up numbers match the prose except A15 and A20. Rules were committed about 2.5 minutes before results, so that order is weak proof of advance planning.

| Test | Other setups tried | Verdict flips? |
|---|---|---|
| T1 CAPE, 1 year | January only +0.7%; from 1950 -7%; since 1990 -18% | No, Fails |
| T2 CAPE, 10 years | Since 1990 -42%. Clark-West is a fair test for nested models, but it asks whether a link exists, not whether the forecast beat the average | No, Weak (A21) |
| T4 10-month rule | p from 0.02 to 0.39 by setup. With no one-month skip p is near 0, which is an artefact of averaged prices | **Depends on setup.** Keep Weak |
| T5 commodities, 1 year | 68 series merged into 35 families: -0.10 to -0.12. Other start months -0.11 to -0.15 | No |
| T6 commodities, 3 years | -0.19 to -0.33 in every version | Pattern holds; **label flips** (A2) |
| T7 | Passed | No |
| T8 credit | +0.01 to +0.03 at all offsets | No, Fails |
| T9 investment boom | One of three offsets reaches p = 0.06 | No, Fails |
| T10 foreign investment | +0.07 to +0.10 with controls | No, Weak |
| T11 growth persists | +0.28 with a 2-year gap; +0.31 within regions; +0.35 with a fixed country list. Explains only about 12% of rank differences | No, Works |
| T12 research fields | 0.20, 0.44, 0.19 with a gap. Holds within broad fields | **Flips to Weak** (A2) |
| Boom test | Nothing outright at 12 months; small at 24 | No, Weak |
| Forecast Test A | Only four editions; p about 0.07 across them | No (A22) |

Look-ahead: T12's minimum-size filter uses later counts, but it drops only 2 of 250 fields. T6's list is today's surviving price series. T11 uses revised data.

## 4. Predictions: my odds

Reasons are given where I differ by 7 points or more, or where no odds were given.

| File | # | File % | Mine % | Why |
|---|---|---|---|---|
| 01 | M1 | 68 | **80** | A11 |
| 01 | M2 | 83 | 85 | Needs a missing-data rule |
| 01 | M3 | 58 | 57 | $90.33 followed a late jump; sources put Brent at about $84-87 a day earlier |
| 01 | M4 | 63 | 57 | |
| 01 | M5 | 45 | 47 | 2026 had three negative first reports |
| 01 | M6 | 60 | 62 | |
| 02 | 1 | 88 | **97** | A tracker had [797 by 25 Dec](https://www.airdatanews.com/airbus-nears-year-end-with-more-than-70-aircraft-deliveries-still-needed-to-hit-2026-target/), so 73 more were needed in six days. Drop it |
| 02 | 2 | 62 | 62 | My simulation from November prices gives 64% |
| 02 | 3 | 55 | **68** | A6 |
| 02 | 4 | 80 | 82 | |
| 02 | 5 | 75 | **65** | Simulation from past price paths gives 61-68%. The six prices mostly share one cause, the war |
| 02 | 6 | 72 | **88** | A35 |
| 03 | S1 | 60 | 63 | |
| 03 | S2 | 65 | 62 | |
| 03 | S3 | 80 | 82 | |
| 03 | S4 | 62 | **55** | The November update shows the yearly widening easing |
| 03 | S5 | 78 | **85** | Nine falls in a row and property renewals still dropping |
| 03 | S6 | 80 | **93** | Needs +0.6 points in four quarters; the past four gave +1.7 |
| 04 | 1 | 70 | **80** | Needs about +22-25%; the lowest outside forecast is about $1tn, though for five firms |
| 04 | 2 | 63 | 61 | Base rate uses December averages, the bet uses closing prices |
| 04 | 3 | 75 | 72 | A23 |
| 04 | 4 | 60 | 60 | |
| 04 | 5 | 58 | 55 | A14 |
| 04 | 6 | 55 | 53 | |
| 05 | 1 | 65 | 66 | |
| 05 | 2 | 70 | 68 | |
| 05 | 3 | 85 | 85 | |
| 05 | 4 | 75 | 75 | The stocks are already fixed; name them now |
| 05 | 5 | 70 | 75 | Depends on a small vendor's count |
| 05 | 6 | 65 | **57** | One quarter's noise is about 5 points. This tests luck, not skill |
| 07 | P1 | 80 | **60** | A10 |
| 07 | P2 | 75 | 70 | The year is over. A [July loss of about $15bn](https://finance.yahoo.com/markets/stocks/articles/jane-street-15-billion-loss-131134588.html) is missing from the file |
| 07 | P3 | 80 | 76 | |
| 07 | P4 | 60 | 60 | 11 of 12 months already over |
| 07 | P5 | 70 | 65 | The line equals the target, which was beaten by only 35 last time |
| 07 | P6 | 93 | 93 | Close to trivial |
| 08 | P1 | none | **25** | Three top places among a large field on about 35 questions is mostly luck. Needs a public agent label, or void |
| 08 | P2 | none | **70** | The last run closed with 123 and a funded contest feeds this one, but one earlier run is a thin base |
| 08 | P3 | none | **90** | Only an update is promised, and the cause has not gone away |
| 08 | P4 | none | **5** as written, **60** as fixed | A9 |
| 08 | P5 | 60 (in the text) | 60 | |
| 08 | P6 | none | **80** | Last four: 30, 12, 22, 13 (the last not confirmed). One of four would have failed |

## 5. "Works" verdicts to downgrade

| File | Signal | Problem | Use instead |
|---|---|---|---|
| RESULTS | T6, T12 | A2 | Weak |
| 01 | Debt-service ratio | One study; real-time score only just above 0.6, where 0.5 is a coin toss | Weak |
| 01 | Business surveys | One 2004 study, seen in search | Weak |
| 01 | Prediction markets | The edge comes largely from a single meeting | Weak, promising |
| 02 | Queue-to-built; project type; discounted capex | Never tested as forecasts | "Useful base rate, untested as a forecast" |
| 03 | Layoff notices | One research team, as the file says | Weak |
| 04 | IPO small-sales rule | In sample; no costs; the general IPO gap shrinks from 20.2% to 8.8% against similar firms | Weak |
| 04 | Sector booms and crash risk | One US study, in sample | Weak |
| 04 | Company guidance | One Japanese study, in search | Weak |
| 04 | Credit plus asset boom | One paper, in sample | Promising, one study |
| 07 | Firm pay rank | One US state | Weak outside it |
| 07 | Output per worker and pay | A same-time link, not a forecast | "Link, not a forecast" |
| 07 | Hot-market start | One setting | Weak |
| 07 | Profit persistence | Only six ten-year windows | "Tendency" |
| 08 | A3, published scores | Real experiments in several markets, but none on contests, chips or forecasts | Works for low-wage and entry-level platforms; **Untested** for Part B |

Pass: market-implied rates one meeting ahead, Wright's law over long spans, T11, and industry pay rank.

## 6. Omissions

- **Late 2026 news:** A3, A4, A5, A6. Also Goldman [raised its 12-month US recession odds to 20%](https://investinglive.com/news/goldman-sachs-trims-2027-us-gdp-forecast-to-2-0-from-2-3/) and cut 2027 growth to 2.0% in mid-December.
- **Jane Street:** the $15bn July loss belongs next to its pay figure in `07`.
- **Sectors:** crypto is not covered anywhere. Bitcoin ended the year near $50,700 [E].
- **Regions:** Africa, Latin America and South-East Asia are thin. Nearly all signal evidence is from the US, so "Fails" or "Works" mostly means "in the US".

## 7. Three claims most likely to mislead a beginner

1. **"Ahead 2.7 points" for NANC** (`05`). It looks like proof that copying Congress pays. Most of the lead vanished in three months and it was probably a technology tilt.
2. **"Works as a tendency ... lagged the bottom fifth by about 25%"** (RESULTS T6). It reads like a trading rule. Nobody can trade these prices and no costs were counted.
3. **"Quadrature's London staff averaged £4.55m"** (`07`). It is an average for 169 people, probably pulled up by a few top earners in a very good year [G], and seen on one website. It is not what a new starter earns.

## 8. Limits of this attack

Most checks are search summaries. I could not open the contest pages, the full Sackett paper, the pilots' accounts or the Nvidia filing. Goldman, chip-law and copper details come from news reports one to three weeks old. My odds are judgements, apart from the simulations noted for `02`.
