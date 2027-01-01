# Batch 2. What companies are spending on and ordering (streams C and O)

> **Corrected after the attack (1 January 2027).** Where this box and the text below differ, trust the box.
> - **SKAN's** +28% covers six months. Against a year earlier its order book is up 14.5%, so sterile filling drops to grade 1.
> - Rival **Stevanato's** engineering sales fell 12% in Q3.
> - **Turbines:** SoftBank gave up reservations in November 2026. GE Vernova's Power orders rose 178% in Q3, which is better proof than its whole-firm order book.
> - **Ciena's** $4.1bn is the accounting measure. Its own backlog figure is $10.9bn.
> - **Circuit boards** qualify and were missed here. See `07f-circuit-boards.md`.

Written 2027-01-01. **[F]** reported fact, **[E]** estimate, forecast or my own sum, **[G]** judgement. `full` = data opened. `search` = only a search summary seen, so weaker. Anything without a mark is [F] and `search`. Scored rows are in `streams/CO.csv`. US spending by industry is in `tests/capex_2026.csv`, done separately.

## 1. Short version

1. **Contracted work is growing fastest in grid building, data-centre trades, turbines, defence, warships and optical parts.** Four US grid builders held $70.1bn of contracted work on 30 September 2026, up 78% in a year [E, my sum, takeovers included].
2. **Defence orders are far ahead of defence factory spending.** Contracted work at RTX, Lockheed and Northrop rose 42%. Capital spending at RTX and Lockheed rose 14%. One missile award could explain up to half of Lockheed's rise.
3. **Several quieter markets show strong orders without AI:** ore-processing machines, sterile drug-filling machines, food and dairy plant, and aircraft-engine repair. English water works show strong spending.
4. **Nuclear has more talk than orders so far.** BWXT's contracted work rose 16%, or about 9% without a takeover. Its chief executive expects demand to become firm orders in 2027.
5. **The falling list is long:** battery factories, analogue chips, chemicals, oil equipment, cold storage, some food makers and one large US freight railway.
6. **Early warnings are showing at grid suppliers.** Pfisterer's first-half orders fell 9%, and NKT's backlog fell for two quarters in a row.

## 2. How the order figures were made

Backlog has no standard meaning. Where possible I used one accounting figure: **contracted work not yet delivered** ("remaining performance obligations"). US-listed firms file it. I compared late September 2026 with a year earlier, for a list of about 65 firms that I chose. So it is a sample, not a census. About 20 of them had no usable current figure.

Limits:
- It includes work bought through takeovers.
- It covers the whole firm, not one market.
- Firms' own "backlog" can differ. Quanta reports $63.7bn of backlog and $41.8bn on this measure.
- Long contracts inflate the total. Earlier research found that a large order book does not predict profit.

**Contracted work, $bn, late September 2026** [F] (`full`; click a name for the data)

| Group | Firm | Now | Year earlier | Growth |
|---|---|---|---|---|
| Grid building | [Quanta](https://data.sec.gov/api/xbrl/companyconcept/CIK0001050915/us-gaap/RevenueRemainingPerformanceObligation.json) | 41.8 | 21.0 | +99% |
| | [MasTec](https://data.sec.gov/api/xbrl/companyconcept/CIK0000015615/us-gaap/RevenueRemainingPerformanceObligation.json) | 19.1 | 11.7 | +63% |
| | [Primoris](https://data.sec.gov/api/xbrl/companyconcept/CIK0001361538/us-gaap/RevenueRemainingPerformanceObligation.json) | 5.9 | 4.4 | +34% |
| | [MYR](https://data.sec.gov/api/xbrl/companyconcept/CIK0000700923/us-gaap/RevenueRemainingPerformanceObligation.json) | 3.4 | 2.3 | +44% |
| Data-centre trades | [EMCOR](https://data.sec.gov/api/xbrl/companyconcept/CIK0000105634/us-gaap/RevenueRemainingPerformanceObligation.json) | 18.6 | 12.6 | +47% |
| | [Everus](https://data.sec.gov/api/xbrl/companyconcept/CIK0002015845/us-gaap/RevenueRemainingPerformanceObligation.json) | 4.8 | 2.7 | +78% |
| | [Sterling](https://data.sec.gov/api/xbrl/companyconcept/CIK0000874238/us-gaap/RevenueRemainingPerformanceObligation.json) | 4.0 | 2.6 | +57% |
| | [IES](https://data.sec.gov/api/xbrl/companyconcept/CIK0001048268/us-gaap/RevenueRemainingPerformanceObligation.json) | 3.5 | 1.7 | +106% |
| Switchgear | [Powell](https://data.sec.gov/api/xbrl/companyconcept/CIK0000080420/us-gaap/RevenueRemainingPerformanceObligation.json) | 2.7 | 1.4 | +93% |
| Turbines and engines | [GE Vernova](https://data.sec.gov/api/xbrl/companyconcept/CIK0001996810/us-gaap/RevenueRemainingPerformanceObligation.json) | 196.7 | 135.3 | +45% |
| | [Caterpillar](https://data.sec.gov/api/xbrl/companyconcept/CIK0000018230/us-gaap/RevenueRemainingPerformanceObligation.json) | 49.4 | 22.5 | +120% |
| | [Baker Hughes](https://data.sec.gov/api/xbrl/companyconcept/CIK0001701605/us-gaap/RevenueRemainingPerformanceObligation.json) | 46.4 | 35.3 | +31% |
| | [Woodward](https://data.sec.gov/api/xbrl/companyconcept/CIK0000108312/us-gaap/RevenueRemainingPerformanceObligation.json) | 4.5 | 3.2 | +41% |
| Battery storage | [Fluence](https://data.sec.gov/api/xbrl/companyconcept/CIK0001868941/us-gaap/RevenueRemainingPerformanceObligation.json) | 8.9 | 5.3 | +68% |
| Optical networks | [Ciena](https://data.sec.gov/api/xbrl/companyconcept/CIK0000936395/us-gaap/RevenueRemainingPerformanceObligation.json) (October) | 4.1 | 2.1 | +95% |
| Defence | [RTX](https://data.sec.gov/api/xbrl/companyconcept/CIK0000101829/us-gaap/RevenueRemainingPerformanceObligation.json) | 340.0 | 251.0 | +35% |
| | [Lockheed](https://data.sec.gov/api/xbrl/companyconcept/CIK0000936468/us-gaap/RevenueRemainingPerformanceObligation.json) | 292.0 | 179.1 | +63% |
| | [Northrop](https://data.sec.gov/api/xbrl/companyconcept/CIK0001133421/us-gaap/RevenueRemainingPerformanceObligation.json) | 109.6 | 91.4 | +20% |
| Smaller defence | [Kratos](https://data.sec.gov/api/xbrl/companyconcept/CIK0001069258/us-gaap/RevenueRemainingPerformanceObligation.json) | 2.7 | 1.5 | +79% |
| | [AeroVironment](https://data.sec.gov/api/xbrl/companyconcept/CIK0001368622/us-gaap/RevenueRemainingPerformanceObligation.json) (October) | 2.0 | 1.1 | +80% |
| Warships | [Huntington Ingalls](https://data.sec.gov/api/xbrl/companyconcept/CIK0001501585/us-gaap/RevenueRemainingPerformanceObligation.json) | 86.2 | 55.7 | +55% |
| Aircraft engines | [GE Aerospace](https://data.sec.gov/api/xbrl/companyconcept/CIK0000040545/us-gaap/RevenueRemainingPerformanceObligation.json) | 212.1 | 176.3 | +20% |
| Alloys | [ATI](https://data.sec.gov/api/xbrl/companyconcept/CIK0001018963/us-gaap/RevenueRemainingPerformanceObligation.json) | 4.3 | 3.6 | +19% |
| Nuclear | [BWXT](https://data.sec.gov/api/xbrl/companyconcept/CIK0001486957/us-gaap/RevenueRemainingPerformanceObligation.json) | 8.6 | 7.4 | +16% |
| | [Centrus](https://data.sec.gov/api/xbrl/companyconcept/CIK0001065059/us-gaap/RevenueRemainingPerformanceObligation.json) | 0.8 | 0.7 | +14%, rounded data |
| Space | [Rocket Lab](https://data.sec.gov/api/xbrl/companyconcept/CIK0001819994/us-gaap/RevenueRemainingPerformanceObligation.json) | 3.6 | 1.1 | +226% |
| | [Viasat](https://data.sec.gov/api/xbrl/companyconcept/CIK0000797721/us-gaap/RevenueRemainingPerformanceObligation.json) | 4.2 | 3.9 | +8% |
| Plant engineering | [Jacobs](https://data.sec.gov/api/xbrl/companyconcept/CIK0000052988/us-gaap/RevenueRemainingPerformanceObligation.json) | 22.3 | 15.7 | +42% |
| | [Fluor](https://data.sec.gov/api/xbrl/companyconcept/CIK0001124198/us-gaap/RevenueRemainingPerformanceObligation.json) | 33.3 | 26.9 | +24% |
| Warehouse robots | [Symbotic](https://data.sec.gov/api/xbrl/companyconcept/CIK0001837240/us-gaap/RevenueRemainingPerformanceObligation.json) | 22.3 | 22.5 | -1% |
| Design software | [PTC](https://data.sec.gov/api/xbrl/companyconcept/CIK0000857005/us-gaap/RevenueRemainingPerformanceObligation.json) | 2.7 | 2.9 | -5% |
| Oil equipment | [TechnipFMC](https://data.sec.gov/api/xbrl/companyconcept/CIK0001681459/us-gaap/RevenueRemainingPerformanceObligation.json) | 15.1 | 16.8 | -10% |
| | [NOV](https://data.sec.gov/api/xbrl/companyconcept/CIK0001021860/us-gaap/RevenueRemainingPerformanceObligation.json) | 4.3 | 5.0 | -15% |
| | [Matrix Service](https://data.sec.gov/api/xbrl/companyconcept/CIK0000866273/us-gaap/RevenueRemainingPerformanceObligation.json) | 0.7 | 1.0 | -24% |

Left out after looking: Honeywell (-52%, distorted by its split) and Xylem (+61%, against +13% in its own stated backlog).

## 3. Market by market

Grades follow `METHOD.md`: 2 = committed and up 15% or more, 1 = slower, announced only or unknown growth, 0 = flat or falling, ? = not found. AI share is my judgement [G] unless a figure is given.

| Market | C | O | Who pays, and the key figures | AI share |
|---|---|---|---|---|
| Chip factories and memory | 2 | ? | Chip equipment sales $48.8bn in Q3, +45% ([SEMI](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-billings-increased-45-percent-year-over-year-in-q3-2026-semi-reports)). Samsung spent KRW 56.9tn in nine months, +77% ([report](https://www.mt.co.kr/en/industry/2026/11/16/2026111616495050808)) | High |
| Advanced packaging | 2 | 2 | [Amkor](https://data.sec.gov/api/xbrl/companyconcept/CIK0001047127/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) capex $1.24bn in nine months, +162% (`full`). ASE plans $10.5bn for 2026 ([TrendForce](https://www.trendforce.com/news/2026/07/31/news-ase-again-raises-2026-capex-to-record-us10-5b-eyes-2x-leading-edge-advanced-packaging-revenue-by-2027/)). Besi orders +96% | High |
| Optical parts | 2 | 2 | July-September capex: [Coherent](https://data.sec.gov/api/xbrl/companyconcept/CIK0000820318/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $776m from $104m; [Lumentum](https://data.sec.gov/api/xbrl/companyconcept/CIK0001633978/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $230m from $76m. [Corning](https://data.sec.gov/api/xbrl/companyconcept/CIK0000024741/us-gaap/PaymentsForCapitalImprovements.json) $1.30bn in nine months, +53% (all `full`) | High |
| Power grid | 1 | 2 | World spending about $550bn in 2026, +20% [E] (IEA, earlier batch). US utilities plan at least $1.4tn for 2026-30 ([Fortune](https://fortune.com/2026/04/14/us-utility-spending-jumps-to-1-4-trillion-amid-ai-construction-boom/)). Hitachi Energy backlog JPY 10.5tn, +14% in six months ([Hitachi](https://www.hitachi.com/en/press/articles/2026/10/1028/)) | Part. Under 10% of Siemens Energy's backlog |
| Data-centre electrical and cooling | ? | 2 | Comfort Systems backlog $17.8bn, +90% ([Zacks](https://www.zacks.com/stock/news/3014213/comfort-systems-q3-earnings-revenues-beat-estimates-backlog-surges)). Munters order intake +70%, book-to-bill 1.6 ([Quartr](https://quartr.com/events/munters-group-mtrs-q3-2026_3eIRXxUR)) | High. Technology was 59% of Comfort's sales |
| Gas turbines | 2 | 2 | [GE Vernova](https://data.sec.gov/api/xbrl/companyconcept/CIK0001996810/us-gaap/PaymentsToAcquireProductiveAssets.json) capex $1.43bn in nine months, +136% (`full`). Siemens Energy book-to-bill 1.54 for the year to September ([release](https://www.siemens-energy.com/global/en/home/press-releases/siemens-energy-reports-record-year-and-sets-ambitious-targets-fo.html)) | Part |
| Battery storage | ? | 2 | Fluence only | Part |
| Nuclear supply | ? | 1 | Urenco order book €21.3bn, +14%, end-2025 ([NucNet](https://www.nucnet.org/news/urenco-reports-record-eur21-3bn-order-book-as-demand-for-enrichment-grows-3-5-2026)). BWXT commercial book-to-bill about 0.68, worked out by [a third party](https://finsee.ai/earnings/bwxt/2026/q3/en/). Doosan backlog +71%, but Q3 orders were mostly gas ([report](https://www.mt.co.kr/en/industry/2026/10/29/2026102916173350416)) | Low |
| LNG plants | 0 | 2 | About 73 bcm a year approved in January-November, against roughly 93 for all of 2025 [E]. US approvals fell by over half ([OGJ](https://www.ogj.com/pipelines-transportation/lng/news/55426288/us-lng-capacity-reaching-fid-fell-by-more-than-half-in-2026)). Technip Energies book-to-bill 2.5, mostly one Qatar job | Low |
| Aircraft engines and repair | 2 | 2 | GE Aerospace Q3 orders $19.0bn, +49%; services +23% ([release](https://www.geaerospace.com/news/press-releases/ge-aerospace-announces-third-quarter-2026-results)). MTU repair sales +21% in the first half, but backlog about flat ([MTU](https://www.mtu.de/newsroom/press/latest-press-releases/press-release-detail/mtu-aero-engines-remains-on-track-with-growth-in-first-half-of-2026-and-raises-free-cash-flow-guidance/)) | Low |
| Defence and munitions | 1 | 2 | Hensoldt nine-month orders +77%, book-to-bill 1.9 ([Quartr](https://quartr.com/events/hensoldt-ag-hag-q3-2026_oq0gkunO)). RENK +34% ([report](https://defence-industry.eu/renk-orders-rise-33-6-as-military-vehicle-demand-pushes-backlog-to-record-e7-6-billion/)). Lockheed won up to [$58.6bn for PAC-3 missiles](https://news.lockheedmartin.com/2026-07-29-Department-of-War-Awards-Lockheed-Martin-58-62B-for-Multiyear-PAC-3-MSE-Production-to-Strengthen-the-Arsenal-of-Freedom) over seven years, final terms not agreed | Low |
| Shipbuilding | ? | 2 | Korea's big three hold about 3.4 years of sales ([Korea Times](https://koreatimes.co.kr/economy/20261227/korean-shipbuilders-high-value-orders-to-offset-risks-in-2027-kis)). Weaker container-ship orders are forecast | Low |
| Space | ? | 2 | Rocket Lab drives the grade. Its own capex [fell 21%](https://data.sec.gov/api/xbrl/companyconcept/CIK0001819994/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) (`full`) | Low |
| Mining and ore processing | 1 | 2 | Metso orders €1.61bn, +28%; backlog €3.88bn, +20% ([report](https://www.inderes.fi/en/releases/metsos-interim-report-january-1-september-30-2026)). Exploration budgets +33% ([S&P](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/10/global-nonferrous-exploration-budgets-growth-2026-gold-copper)). Top 20 miners' capex only +3.8% [E] | Low |
| Subsea cables | ? | 2 | Power: NKT backlog €12.4bn, from €10.2bn at end-2025 and €13.5bn in March. Telecom: over $22bn planned to 2029, announced only ([Light Reading](https://www.lightreading.com/cable-technology/2026-in-review-ai-is-redrawing-subsea-cable-map)) | Power low, telecom high |
| Water | 2 | 1 | United Utilities £1.53bn, +41%, year to March ([report](https://smartwatermagazine.com/news/newsroom/united-utilities-raises-annual-investment-forecast-above-2bn)). [American Water](https://data.sec.gov/api/xbrl/companyconcept/CIK0001410636/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $2.41bn in nine months, +16% (`full`). Xylem backlog +13%, sales flat | Low for works |
| Drug manufacturing | 2 | 2 (filling machines) | [Lilly](https://data.sec.gov/api/xbrl/companyconcept/CIK0000059478/us-gaap/PaymentsToAcquireOtherPropertyPlantAndEquipment.json) $8.4bn in nine months, +59% (`full`). Without Lilly, four peers rose 10%. SKAN backlog CHF 442m, +28% since December. Samsung Biologics' first-half orders were weak ([report](https://en.edaily.co.kr/news/eda202607315069/)) | Low |
| Rail | ? | 1 | Wabtec backlog above $31bn, +23% ([Nasdaq](https://nasdaq.com/articles/wabtec-q3-earnings-call-highlights)). Alstom orders +5%, and it is under profit pressure | Low |
| Airports | 1 | ? | $88bn in 2025; growth not found | Low |
| Food processing plant | 0 | 2 | GEA orders +20%. But [Tyson](https://data.sec.gov/api/xbrl/companyconcept/CIK0000100493/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json), [ADM](https://data.sec.gov/api/xbrl/companyconcept/CIK0000007084/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) and [General Mills](https://data.sec.gov/api/xbrl/companyconcept/CIK0000040704/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) cut capex by 17% together [E, `full`] | Low |
| Warehouse automation | ? | 0 | KION automation orders -12% in nine months, against a record. Daifuku +57%, driven by chip-factory systems ([Quartr](https://quartr.com/events/daifuku-6383-q3-2027_F9NWHvaM)) | Mixed |
| Industrial software | ? | 1 | Siemens Digital Industries orders +9%, including hardware | Low |
| Telecom networks | 1 | ? | World capex about +5% in the first half ([Dell'Oro](https://www.delloro.com/newsroom/worldwide-telecom-capex-rises-5-percent-in-1h26/?article_lang=en)) | Part |
| Hospitals, US | 1 | ? | [HCA](https://data.sec.gov/api/xbrl/companyconcept/CIK0000860730/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) +7%, [Tenet](https://data.sec.gov/api/xbrl/companyconcept/CIK0000070318/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) -15% (`full`). Surveys of non-profit hospitals [disagree](https://hlth.com/insights/news/hospital-budgets-tighten-as-ai-becomes-the-new-battleground-for-growth-2026-03-26) | Low |

**2027 plans, announced only.** Samsung and SK hynix expect more memory spending; Micron is put at about $40bn. AEP raised its five-year plan to $100bn ([release](https://www.morningstar.com/news/pr-newswire/20261123ln04379/utility-spending-plans-grow-as-large-new-power-customers-sign-on)). Howmet expects to spend more than its 2026 total of over $500m. Severn Trent guides to £2.3-2.5bn for the year to March 2027.

## 4. Where spending is falling

| Market | Figure | Period | Read |
|---|---|---|---|
| Battery and clean-tech factories | World $31.7bn, -27%. US battery factories $3.2bn, -43% ([Rhodium](https://rhg.com/research/clean-investment-monitor-q3-2026-global-clean-technology-manufacturing/)) | Q3 2026 | `search` |
| Analogue and power chips | [Texas Instruments](https://data.sec.gov/api/xbrl/companyconcept/CIK0000097476/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $1.65bn, -54%; [onsemi](https://data.sec.gov/api/xbrl/companyconcept/CIK0001097864/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $0.08bn, -69% | Jan-Sep 2026 | `full` |
| Chemicals | [LyondellBasell](https://data.sec.gov/api/xbrl/companyconcept/CIK0001489393/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $0.84bn, -41%. Confirmed European projects fell from €7.6bn in 2022 to €1.5bn in 2025 ([Cefic](https://cefic.org/news/chemical-plant-closures-surge-six-fold-in-europe-since-2022-reaching-37mt-new-report-finds/)) | Jan-Sep 2026; 2025 | `full`; `search` |
| Oil equipment orders | TechnipFMC, NOV and Matrix Service together -12% [E] | Sep 2026 | `full` |
| Cold storage | [Americold](https://data.sec.gov/api/xbrl/companyconcept/CIK0001455863/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $0.35bn, -20%; [Lineage](https://data.sec.gov/api/xbrl/companyconcept/CIK0001868159/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $0.48bn, -5% | Jan-Sep 2026 | `full` |
| US freight rail | [CSX](https://data.sec.gov/api/xbrl/companyconcept/CIK0000277948/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $1.71bn, -23%; but [Union Pacific](https://data.sec.gov/api/xbrl/companyconcept/CIK0000100885/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) +1.5% | Jan-Sep 2026 | `full` |
| Injection packaging | [West Pharmaceutical](https://data.sec.gov/api/xbrl/companyconcept/CIK0000105770/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) $0.13bn, -40% | Jan-Sep 2026 | `full` |
| Some big drug makers | [Pfizer](https://data.sec.gov/api/xbrl/companyconcept/CIK0000078003/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) -14%, [Merck](https://data.sec.gov/api/xbrl/companyconcept/CIK0000310158/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json) -5%. Novo calls 2025 its [peak year](https://www.pharmamanufacturing.com/editors-review/article/55407744/glp-1-pill-market-fuels-manufacturing-race-between-eli-lilly-and-novo-nordisk) | Jan-Sep 2026 | `full`; `search` |
| Offshore wind | Ørsted gross investment -27% ([report](https://greentechlead.com/?p=54723)), though Vestas won 2.8 GW of UK orders | H1 2026 | `search` |

A fall can simply follow the end of a building programme. That may explain Texas Instruments and West [G, not checked].

## 5. Who supplies the scarce step: leads only

These are names to check for pay in batch 7. **None has been checked for pay or hiring here.** "Not found" means no staff count was seen. All `search`.

| # | Firm, country | Scarce step | Staff | Evidence |
|---|---|---|---|---|
| 1 | Pfisterer, Germany | High-voltage cable joints | 1,510 | Backlog €340m in June, but H1 orders -9% ([report](https://www.pfisterer.com/sites/default/files/2026-08/20260819_HJB%202026_EN_final.pdf)) |
| 2 | Trench Group, Germany | Transformer bushings | Not found | Doubling capacity by 2030 ([release](https://bebeez.eu/2026/12/10/new-bushing-plant-in-turkiye-trench-group-accelerates-capacity-expansion-for-global-grid-build-out/)). GE Vernova has agreed to buy it |
| 3 | Maschinenfabrik Reinhausen, Germany | Tap changers | About 5,400, over the size limit | US plant capacity +25% ([company](https://onload.reinhausen.com/en/07-2025/capacity-increase-plant-expansion-maschinenfabrik-reinhausen/)) |
| 4 | Powell Industries, US | Custom switchgear | Not found | Contracted work +93% (section 2) |
| 5 | MYR Group, US | Power-line building | Not found; may be over the limit | Contracted work +44% (section 2) |
| 6 | Lasertec, Japan | Mask inspection for advanced chips | 1,163 (June 2025) | Orders ¥237.5bn, +126% ([company](https://www.lasertec.co.jp/en/ir/plan/message.html)). Average pay put at [¥16.8m](https://the-shashi.com/en/tse/6920/workforce/), weak source |
| 7 | Besi, Netherlands | Chip-stacking machines | Not found | Orders €343m, +96% ([company](https://www.besi.com/investor-relations/press-releases/2026/)) |
| 8 | ficonTEC, Germany (owner RoboTechnik, China) | Aligning light parts to chips | 51-200 on LinkedIn, likely old | One order of about $36m ([report](https://www.chinatechnews.com/2026/05/04/121120-robotechnik-rides-ai-wave-as-semiconductor-orders-surge-past-140-million)) |
| 9 | AXT, US and China | Indium phosphide wafers | Not found | Backlog above $100m; Chinese export permits are the limit ([report](https://www.nasdaq.com/articles/axti-q2-earnings-call-highlights-ai-capacity-expansion)) |
| 10 | SKAN, Switzerland | Sterile isolators | Not found | H1 orders CHF 248m, +16% ([release](https://www.ad-hoc-news.de/boerse/news/ad-hoc-mitteilungen/skan-ag-ch0013396012/69961867)) |
| 11 | Syntegon, Germany | Sterile filling lines | Not found; may be over the limit | Record backlog €1.3bn ([report](https://manufacturingchemist.com/syntegon-delivers-continued-sales-growth-and-margin-expansion)) |
| 12 | Simtra, US and Germany | Contract sterile filling | About 3,000; plans 1,000 more by 2028 | $250m building opened ([report](https://www.pharmamanufacturing.com/industry-news/news/55418209/simtra-opens-250m-sterile-injectable-manufacturing-addition-in-indiana)) |
| 13 | INCOG BioPharma, US | Contract sterile filling | Plans nearly 1,000 by 2030 | $200m expansion ([report](https://pharmamanufacturing.com/industry-news/news/55339009/incog-biopharma-plans-200m-indiana-expansion-to-boost-injectable-capacity)) |
| 14 | Grand River Aseptic, US | Contract sterile filling | Not found | $100m expansion ([report](https://www.pharmamanufacturing.com/industry-news/news/55371098/grand-river-aseptic-manufacturing-invests-100m-in-sterile-fill-finish-capacity)) |
| 15 | GTT, France | Tank design for gas ships | Not found | 299 units on order; 80 won in nine months, though sales fell 5% ([release](https://menafn.com/1111856647/GTT-Q3-2026-Activity-Update-Press-Release)) |
| 16 | Doncasters, UK | Turbine blade castings | Not found | $52m German expansion ([report](https://www.foundrymag.com/molds-cores/news/55369906/investment-casting-plant-expansion-underway-doncasters-precision-castings)) |
| 17 | Consolidated Precision Products, US | Engine and turbine castings | Not found | GE Aerospace has [agreed to buy it](https://www.geaerospace.com/news/press-releases/ge-aerospace-announces-third-quarter-2026-results) |
| 18 | Škoda JS, Czechia | Reactor control-rod drives | Not found | Exclusive supplier for Rolls-Royce small reactors ([WNN](https://world-nuclear-news.org/articles/skoda-js-to-supply-control-rod-drives-for-rolls-royce-smrs)) |
| 19 | Sheffield Forgemasters, UK (state-owned) | Large reactor forgings | Not found | [£3.7m development contract](https://www.rolls-royce-smr.com/press/rolls-royce-smr-signs-ps37m-contract-with-sheffield-forgemasters), date not seen |
| 20 | American Pacific, US | Rocket oxidiser | Not found | Named as the only US source ([report](https://breakingdefense.com/2026/01/with-the-boom-for-solid-rocket-motors-for-missiles-a-perilous-crunch-in-the-supply-chain/)) |
| 21 | Eurenco, France | Powders and explosives | 1,100 in 2023, old | [€300m loan](https://eurenco.com/eurenco-raises-e300-million-to-accelerate-its-industrial-expansion-in-europe/) for new capacity |
| 22 | Chemring, UK | Explosives and flares | About 2,300 in 2022, old | Order book £1.4bn, flat at constant currency ([report](https://www.ii.co.uk/analysis-commentary/ii-view-ambitious-chemring-expects-bounce-back-2027-ii541125)) |
| 23 | X-Bow, US | Solid rocket motors | Not found | Bought Evolution Space to add capacity ([report](https://www.militaryaerospace.com/home/news/55363022/x-bow-systems-acquires-evolution-space-to-expand-hypersonic-and-srm-capabilities)) |
| 24 | Global Marine, UK | Laying and mending subsea cable | Not found | New ship due 2029 ([DCD](https://www.datacenterdynamics.com/en/news/china-to-launch-new-cable-laying-vessel-next-month-global-marine-group-commissions-new-vessel/)). An operator says building slots are [booked into the 2030s](https://www.lightreading.com/optical-networking/vocus-warns-on-subsea-capacity-crunch) |

Two of these (2 and 17) are being bought by turbine or engine makers. A third firm, Precision Custom Components, now belongs to BWXT. Little-known firms at a narrow point may not stay independent [G].

## 6. What could stop it, and the early warning [G]

| Market | How it stops | Watch |
|---|---|---|
| Chips, packaging, optical, data-centre trades | The large cloud firms cut capex | Their quarterly guidance. Vertiv has said it will stop publishing orders |
| Grid | Regulators refuse price rises, or suppliers catch up | Orders at Pfisterer and NKT, which already slipped |
| Turbines | Buyers give up slots, as after 2001 | Cancellations and deposits |
| Defence | Final prices or yearly budgets fall short | Lockheed's missile contract being finalised |
| Engine repair | New engines need fewer visits; older aircraft retire | Services orders growing under 10% |
| Sterile filling | Drug makers finish plants together | SKAN and Syntegon orders |
| Ore processing | Copper and gold prices fall | Metso equipment orders |
| Water, England | Slow start and planning delays | Yearly company spending reports |

## 7. Gaps and weak points

- **Grades rest on few firms.** Space, battery storage, packaging, ore processing and subsea cables each lean on one or two companies.
- **Growth is not always yearly.** NKT and SKAN are measured from December 2025, Hitachi Energy and Alstom from March 2026.
- **Takeovers were not removed**, so growth for the US builders is overstated by an unknown amount.
- **LNG compares approvals from two trackers**, and 2026 covers 11 months. Cash spent on earlier approvals was not found, so the 0 could be too harsh.
- **Sources conflict.** One article puts Lilly's nine-month capex near $16.0bn; Lilly's filed cash-flow figure is $8.4bn, which I used. Coherent's quarterly capex is $776m in filed data and $556m in an article.
- **Lilly is missing from `tests/capex_2026.csv`.** It files capex under `PaymentsToAcquireOtherPropertyPlantAndEquipment`, a tag the test scripts do not fetch. So the +2.5% shown there for drug makers is too low. Other firms may be missed the same way.
- **Not found:** Rolls-Royce, Safran, BAE, Stadler, Tetra Laval, Lonza capex, AtkinsRéalis nuclear orders, airport growth, the data-centre share of most grid orders, and current staff counts for most firms in section 5.
- Company press releases and news summaries were not opened. Only the filed US data were.
