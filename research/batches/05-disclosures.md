# Batch 5: Who bought what, and has copying them ever paid?

Research date: 2027-01-01. Labels: [F] fact, [E] estimate, [G] guess. Source marks: `full` = page, paper or data file opened; `abstract` = official abstract read through the OpenAlex database, not the paper; `search` = search summary only. SEC, Congress, fund and news pages could not be opened, so most current figures are `search`, and many come from trackers that repackage filings. Nothing here is investment advice. Congress trades are legally required disclosures. Nothing here alleges wrongdoing.

## Short answer

| Signal | Horizon claimed | Did the insider earn it? | Could a copier earn it after the filing? | Verdict for a copier |
|---|---|---|---|---|
| 13F, famous managers | 3-12 months | Some did. Average hedge fund stock-picking edge is small | Strong old backtests. Live funds: one well behind, one about level, one closed | **Weak** |
| 13F, crowded consensus names | 3-12 months | Mixed | Level with the index over ten years, behind large growth. 2026 was among the worst stretches on record | **Weak** and unstable |
| Form 4 purchases | 1-12 months | Yes, more than 6% a year in old data | Most is gone by the day after filing. What is left sits in tiny, costly stocks | **Weak** |
| Form 4 sales | 1-12 months | No | No | **Fails** |
| Total insider buying as a market timer | 12 months | Some old evidence | Little modern out-of-sample proof | **Weak** |
| Congress, all members | 1-12 months | No, after 2012 | No | **Fails** |
| Congress, leaders only | Up to 12 months | One study says yes, by a lot | No test found from filing dates | **Untested** |
| Activist 13D filings | Days to 1 year | Yes | Part of the jump comes before filing | **Weak** |
| High short interest (avoid the stock) | 1-12 months | Yes, before fees | Shorting it: no, after borrow fees | **Weak** as a warning, **Fails** as a short |
| Public options flow | 1-5 days | Traders with private order data, yes | Weaker public signal, no after-cost profit found | **Weak**. Paid alert feeds **Untested** |

The main error to avoid is mixing up two returns. One starts on the **trade date**. The other starts on the **day after the filing**. Only the second is open to the public.

The main rival is a cheap S&P 500 fund. For tilted portfolios the fair rival is an index with the same tilt, such as large growth. For market timing it is "stocks usually rise". The S&P 500 rose 6.14% in 2026 before dividends and closed at 7,265.61 [F] ([TradingView/Reuters](https://www.tradingview.com/news/tradingview:bc713da30094b:0-spx-s-p-500-ends-2026-with-6-gain-as-us-equities-deliver-weakest-year-since-2022/), 31 Dec 2026, `search`). With dividends it made roughly 7% [E] ([DQYDJ](https://dqydj.com/2026-sp-500-return/), `search`).

## 1. Institutional 13F filings

**The rule [F].** Managers with at least $100 million of listed US stocks report quarter-end holdings within 45 days. A 2020 plan to lift the threshold to $3.5 billion was not adopted. Next deadline: 16 February 2027 ([finrep.ai](https://www.finrep.ai/blog/13f-filing-deadline-2026-a-practitioner-walkthrough), 2026, `search`).

**What is missing [F].** Short sales, cash, bonds, most non-US shares and everything since quarter-end. Option lines do not show strike, expiry or money at risk.

**A 2026 example of why that matters.** Situational Awareness LP showed about $8.3-8.5 billion of put options on chip stocks at 31 March. By 30 June it showed almost none, and $20.2 billion of shares. By 30 September the filing was $1.58 billion, 66% in calls [F, as reported]. Press accounts report a margin-call unwind in July and a 65% third-quarter loss. That loss is unconfirmed, and its size is disputed ([copiocapital](https://copiocapital.com/blog/leopold-aschenbrenner-situational-awareness-fund-portfolio), [linas](https://linas.substack.com/p/ex-openai-aschenbrenner-13f-q1-2026-short-semiconductors), 2026, `search`). A copier saw each position up to 45 days late and never saw the risk.

### Latest quarter: holdings at 30 September 2026, mostly filed 16 November 2026
All [F] as reported by trackers, all `search`. Check EDGAR before using any number.

| Manager | Reported value | Main moves |
|---|---|---|
| [Berkshire Hathaway](https://tickersage.com/funds/berkshire-hathaway/) | $304.2bn, 30 positions | New: Bending Spoons. Lennar about doubled. Capital One -62%. No exits |
| [Pershing Square](https://tickersage.com/funds/pershing-square/) | $30.8bn, 16 | New: Intercontinental Exchange, Alcon. Microsoft -34.5%. Hertz sold. A third is its own listed vehicle |
| [Bridgewater](https://13f.finance/) | $23.0bn, about 974 | [Microsoft -69%, Nvidia -30%](https://brickaccretive.substack.com/p/q3-13fs-the-rotation-within-ai) |
| [Tiger Global](https://fourweekmba.com/ai-tiger-global-cut-alphabet-42-and-tsmc-36-in-q3-13f-shows/) | $20.2bn, 45 | Alphabet -42%, TSMC -36%, Meta -20%. New: Ferrari |
| [Coatue](https://13f.finance/) | $54.5bn, 70-73 (another tracker: $60.5bn) | Added Microsoft, Meta, Intel |
| [Appaloosa](https://tickersage.com/funds/appaloosa/) | $7.6bn, 24 | New: Oracle (trackers disagree on others). Sold AMD, Broadcom, Qualcomm |
| [Duquesne](https://seekingalpha.com/article/4977280-tracking-stanley-druckenmillers-duquesne-family-office-portfolio-q3-2026-update) | $4.47bn, 65 | 18 new, 48 closed. Natera about 17% |
| [Third Point](https://intellectia.ai/blog/13f-filings-q3-2026-what-berkshire-hedge-funds-bought-sold) | about $4.5bn, 33 | Meta new at $475m. Left Amazon and ASML. Alphabet -83% |
| [Lone Pine](https://brickaccretive.substack.com/p/q3-13fs-the-rotation-within-ai) | not found | Meta new at $908m. Also Amazon, Danaher |
| [Baupost](https://brickaccretive.substack.com/p/q3-13fs-the-rotation-within-ai) | not found | Cut Alphabet. New: Honeywell Aerospace |
| [Situational Awareness](https://tracefour.com/trackers/aschenbrenner) | $1.58bn with options | See above |

Across 26 watched funds, 7 left Alphabet or cut it by a quarter or more. Five opened or raised Meta, and five did so in Danaher ([Unusual Whales](https://unusualwhales.com/news/alphabet-most-cut-meta-danaher-most-added-third-quarter-13f-roundup-2026-11-24), 24 Nov 2026, `search`). Managers disagreed: Tiger cut Meta while Lone Pine opened it. Turnover matters too. Duquesne closed 48 positions in one quarter, so much of its June list was stale by September.

**Crowding.** Goldman's crowding measure hit a record in Q3 2026. The median hedge fund holds about 70% of its long book in ten stocks [E] ([Edge and Odds](https://www.edgeandodds.com/your-daily-edge-23-november-2026/), 23 Nov 2026, `search`). Its 50-stock "VIP" basket was down about 3% for the year to 19 November, against +6% for the S&P 500 ([Hedge Fund Alpha](https://hedgefundalpha.com/news/hedge-funds-ai-13f-2026/), Nov 2026, `search`). July was its worst month against the index in over 20 years of data ([CNBC](https://www.cnbc.com/2026/08/21/goldman-hedge-funds-historic-underperformance-sp500-degrossing.html), 21 Aug 2026, `search`). Over the long run it has won 58% of quarters since 2001. My check: 58% of about 100 quarters is roughly 1.6 standard errors above a coin flip, so even that record is not conclusive [E].

### Evidence: manager return versus copier return

| Study | Period | Result | Which return? |
|---|---|---|---|
| [Griffin and Xu 2009](https://doi.org/10.1093/rfs/hhp026), `abstract` | Before 2009 | Hedge funds beat mutual funds at stock picking by only 1.32% a year, and not on an equal-weighted basis | Manager |
| [Agarwal and others 2013](https://doi.org/10.1111/jofi.12012), `abstract` | Before 2013 | Holdings kept **confidential** did better for up to 12 months | Manager. The best ideas are the ones hidden |
| [Martin and Puthenpurackal 2008](https://www.valuewalk.com/imitation-sincerest-form-flattery-warren-buffett-berkshire-hathaway/), `search` | Older Berkshire data | Copying Berkshire the month after disclosure beat the S&P by 10.75% a year. A second summary says 14.26% | Copier, one hand-picked manager |
| [Jivraj and others 2020](http://wp.lancs.ac.uk/fofi2020/files/2020/04/FoFI-2020-090-Farouk-Jivraj.pdf), `search` | Before 2020 | Hedge funds' "best ideas" still beat the S&P at a 45-47 day lag. Size not found | Copier, backtest |
| [Verbeek and Wang 2013](https://rpc.cfainstitute.org/research/cfa-digest/2013/11/better-than-the-original-the-relative-success-of-copycat-funds-digest-summary), `search` | 1985-2008 | Copies matched the original mutual funds: +0.02% a month after costs | Copier. Matching a fund is not beating the index |
| [Miori and Cucuringu 2022](https://arxiv.org/abs/2209.08825), `full` | 13F history | Following net 13F buying lost money. Betting **against** it gave a Sharpe ratio near 1 at about 21 days, but nothing in the most widely held stocks | Signal starts at **quarter-end**, before the public sees it. Not tradable as shown |
| [13F placebo test, Aug 2026](https://doi.org/10.2139/ssrn.7204639), `abstract` | 2013-2026, 26 managers, 29,421 events | New and raised positions moved **-0.07%** over two days against a control. No clear effect | Copier, short window. New paper, not peer reviewed |

Berkshire also shows decay. Over 2006-2025 its own stock made about 11.3% a year, against 11.0% for the S&P 500 [E] ([joelin.cc](https://joelin.cc/en/p/6459), `search`; another source says 11.8% against 10.4%). The huge edge came earlier.

**13F verdict: Weak.** Backtests pick managers already known to have won. Live funds do not show that edge (section 5).

## 2. Corporate insiders

**The rule [F].** US directors, officers and 10% owners file Form 4 within two business days. From 18 March 2026 directors and officers of foreign companies listed in the US must also file, unless home rules are judged similar ([MoFo](https://www.mofo.com/resources/insights/260309-sec-adopts-rules-for-section-16-reporting), 9 Mar 2026, `search`). In the EU the limit is three business days (general knowledge, not re-checked). A 10b5-1 plan sets trades in advance, so those sales say little about today's view.

**Current activity**
- Insiders at 585 US companies bought in November 2026. The buyer-to-seller ratio reached **0.56**, an 18-month high, as the S&P 500 entered a correction ([Bloomberg via Advisor Perspectives](https://www.advisorperspectives.com/articles/2026/11/30/insider-buying-stocks-18-month-high-november), 30 Nov 2026, `search`) [F].
- A separate count found 1,029 buyers at 620 companies, the most since May 2023 ([Equibles](https://equibles.com/research/insider-buying-hit-its-highest-month-since-may-2023-as-ai-stocks-fell-in-november), `search`) [E].
- By December the ratio was 0.45 on [GuruFocus](https://www.gurufocus.com/economic_indicators/4359/insider-buysell-ratio-usa-overall-market) (long-run average 0.39) but about 0.05 on [Average Insider](https://www.averageinsider.com/insider-buy-sell-ratio), both `search`. Vendors count differently. Never mix their series.
- Named buyers in November included executives at Palantir, Coherent, Intel and Akamai (Bloomberg, above). One Six Flags director bought about $14.9 million on 6-10 November ([Clearfeed](https://clearfeedlabs.com/reports/insider-cluster-buys/), `search`).
- Sales remain far larger. One tally of 46 AI and technology insiders counts $11.7 billion sold from 1 January to 18 December 2026 ([FourWeekMBA](https://fourweekmba.com/ai-insider-selling-tracker/), `search`) [E]. Many December sales were under 10b5-1 plans.

### What the insiders earned
- Purchases earned **more than 6% a year** above benchmark. Sales earned nothing significant ([Jeng and others 2003](https://doi.org/10.1162/003465303765299936), `abstract`). The authors say they measure insiders' own returns, not what others could earn.
- "Opportunistic" trades earned **0.82% a month**. Calendar-like "routine" trades earned about zero. Data 1986-2007 ([Cohen and others 2012](https://doi.org/10.1111/j.1540-6261.2012.01740.x), `abstract`).
- In 1975-1995 the predictive power came from **smaller firms** and from purchases. Sales predicted nothing ([Lakonishok and Lee 2001](https://doi.org/10.1093/rfs/14.1.79), `abstract`).

### What a copier could earn after the filing
- **Best test found.** 13,534 purchase lines in US stocks worth $30-500 million, 2018-2024. A portfolio held for 30 days earned 2.10% a month above the risk model (t = 5.28). **Skip the first day and it falls to 0.68% (t = 1.78), which is not significant.** Buying every 2024 filing made 0.3% after a 3% round-trip cost, with a range of -1.4% to +2.2%. A $50,000 order was over 5% of normal daily volume in 53% of cases ([Zhao, Sept 2026](https://arxiv.org/abs/2602.06198), `full`, preprint).
- **Large companies.** 139 clusters of insider buying in S&P 500 stocks, Sept 2024 to Sept 2026: +0.9% after 30 trading days (t = 0.96) and **-3.4% after 90** (t = -2.03). The author warns that it covers one market regime and overlapping events ([GitHub study](https://github.com/AshtonInvestabot/insider-cluster-study), `full` for the README). It starts at the last purchase date, so it is generous to a copier.
- **How much is gone before filing?** One 2026 working paper says 70-80% ([summary](https://aimandemircan.substack.com/p/cluster-insider-buying-in-2026-what), `search`). A vendor study of 1,414 purchases says 60% of the month's gain came before a copier could buy ([Talval](https://talval.com/learn/is-insider-buying-priced-in-before-you-see-it), Dec 2026, `search`). Neither is peer reviewed.
- **Decay.** Across 97 published signals, returns fell 26% out of sample and 58% after publication ([McLean and Pontiff 2016](https://doi.org/10.1111/jofi.12365), `abstract`). A blog backtest finds clusters made -0.20% in 2017 to early 2026, with the older result driven by 2008 ([donttrade](https://donttrade.substack.com/p/the-insider-buying-edge-was-mostly), `search`). A thesis covering 2008-2024 still finds opportunistic trades ahead of routine ones ([Aalto](https://aaltodoc.aalto.fi/server/api/core/bitstreams/fbbd1ec6-d5b4-44dd-881d-144ffd0ea21c/content), `search`).

**Outside the US.** In the largest European sample, insiders generally did not earn abnormal profits, especially on the continent ([Gebka and others 2017](https://research-information.bris.ac.uk/en/publications/profitability-of-insider-trading-in-europe-a-performance-evaluati/), `search`). A German study found outsiders can hardly profit ([TUM](https://www.fa.mgt.tum.de/fileadmin/w00chf/cefs/Working_Paper/200804_cefs_wp.pdf), `search`). In India, insider trades predicted returns for up to a year in 2008-2014, and a later study found lower returns after the 2015 rules ([NSE papers](https://nsearchives.nseindia.com/research/content/1516_BS3.pdf), `search`).

**As a market timer.** Net insider buying explained up to 60% of the variation in one-year market returns in 1975-1989 ([Seyhun 1992](https://doi.org/10.2307/2118390), `abstract`). That is in-sample, over only 15 years. Buying rose near the 2015 and 2018 lows, but also in 2008 before further losses (Bloomberg coverage above). The simple rival is strong: the index was higher 12 months later in about 75% of months since 1950 (my calculation from [monthly data](https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv), price only, `full`).

**Insider verdict: purchases Weak, sales Fails, market timing Weak.**

## 3. US Congress

**The rule [F].** Under the 2012 STOCK Act, members report trades within 30 days of learning of them and no later than 45 days after the trade. Amounts are wide ranges. The late fee is $200 and can be waived. No member has been prosecuted under the Act ([political.org](https://political.org/2026/12/04/late-stock-trade-reports-carry-just-a-200-fee-and-no-member-has-been-prosecuted-under-the-stock-act/), 4 Dec 2026, `search`).

**2026 activity.** Counts depend on method: 3,340 stock trades by 90 members to 9 December ([Finitrade](https://www.finitrade.com/research/congress-stock-trades-2026)), or 11,280 transactions of all kinds by 138 members to 16 October ([Kapitol](https://kapitol.ai/articles/congressional-stock-trading-statistics)), both `search`. Ro Khanna's household was about 41% of the second count. A "what Congress is buying" list can mostly reflect one household.

**Disclosed trades reported in 2026** (all `search`)
- Nancy Pelosi's filings cover trades made by her husband. They show sales and option exercises in January, call options on Intel and Uber in May, and Bloom Energy and Intel in July. Her office has said she owns no stocks and had no role. She leaves Congress in January 2027, so these filings end ([Kapitol](https://kapitol.ai/articles/nancy-pelosi-latest-stock-trades)).
- Lucy McBath filed a 334-page report in December. One tracker counts 1,879 trades disclosed 49 to 2,346 days after they were made; another counts 3,013 ([Unusual Whales](https://unusualwhales.com/news/rep-lucy-mcbath-late-stock-trade-report-aapl-2026-12-23), [Capitol Markets](https://capitolmarkets.org/news/lucy-mcbath-3013-trades-one-report-2026-12-23), 23 Dec 2026).
- NOTUS reported late filings by members of both parties, including Michael Rulli, Shri Thanedar and Derek Tran ([1](https://www.notus.org/money/michael-rulli-stock-disclosures), [2](https://www.notus.org/money/thanedar-tran-mann-stock-act)). Some other offices dispute similar reports about them.
- One tracker found 67 of 488 reports in 2026 (13.7%) had at least one trade disclosed after 45 days, its highest share in five years ([Signal8](https://signal8.ai/learn/market-structure/stock-act-report-2026)) [E].

**Ban on trading: not law at 1 January 2027 [F].**

| Date | Event (`search`) |
|---|---|
| 22 July 2026 | House passes H.R. 7008, [232-198](https://www.govtrack.us/congress/votes/119-2026/h280) |
| 30 Sept 2026 | Senate procedural vote [53-47, short of 60](https://www.congress.gov/bill/119th-congress/house-bill/7008) |
| 9 Dec 2026 | House passes a wider version, [296-126](https://www.washingtonpost.com/politics/2026/12/09/house-passes-bill-banning-stock-trading-all-branches-government/). It bars buying by members, the president, vice president, justices and close family. Existing shares may be kept. A stricter rival won [242-177 but needed two-thirds](https://www.yahoo.com/news/politics/articles/house-passed-stock-trading-ban-190852033.html) |
| 16 Dec 2026 | [Senate effort stalls](https://www.nbcnews.com/politics/congress/push-ban-lawmakers-president-buying-stocks-stalls-senate-rcna614958). It is likely to return in the new Congress |

A bill not enacted by the end of a Congress must start again.

### Evidence
- **1993-1998, senators:** purchases beat the market by 0.85% a month ([Ziobrowski and others 2004](https://doi.org/10.1017/s0022109000003161), `abstract`). Trade dates, and before the STOCK Act.
- **2012-2020:** no sign of skill. House purchases trailed by 0.26% and House sales by 0.11% over six months ([Belmont and others 2022](https://ideas.repec.org/a/eee/pubeco/v207y2022ics0047272722000044.html), `search`).
- **2012-2023, all members and families:** on average they trailed or at best matched the market, and traded like retail investors following public signals ([Chen and Sacerdote, April 2026](https://doi.org/10.3386/w35041), `abstract`).
- **Leaders:** similar to matched peers before promotion, then ahead by **47 percentage points a year** ([Wei and Zhou 2025](https://doi.org/10.3386/w34524), `abstract`). Very few people become leaders, and the gap is against peers, not an index. I found no return measured from filing dates.
- **Dissent:** one study finds senators earned 4.9% over three months after the **trade** ([Hanousek and others 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9560883/), `full` abstract and parts). The same paper says trades on average do not beat their own industry.
- **Copier, bullish:** stocks rose over 0.9% in the month after disclosure, but not after the trade itself. The author links this to copying and suggests it is temporary ([Lazzaretto 2024](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4816497), `search`). Another study finds negative returns 6-12 months later ([Strategic Management Journal](https://doi.org/10.1002/smj.3459), `search` for that result).
- **Copier, bearish:** across 17,859 disclosures, 2020 to August 2025, copying purchases trailed the S&P 500 by 5.36 points after a year. Sales trailed by 6.39. The gap between them was about zero ([Equibles](https://equibles.com/research/what-happens-after-congress-buys-or-sells-a-stock-evidence-from-17-859-disclosures), `search`, vendor study).

In 2025 only about 32% of 311 estimated member portfolios beat the S&P 500 ([Unusual Whales](https://unusualwhales.com/congress-trading-report-2025), Jan 2026, `search`) [E]. Headlines show the winners.

**Congress verdict: Fails for members as a group. Leaders Untested for copiers.**

## 4. Activists, short interest and options flow

**Activist 13D filings.** Since 5 February 2024 the first filing is due five business days after crossing 5%, down from ten calendar days ([Paul Weiss](https://www.paulweiss.com/insights/client-memos/sec-adopts-schedule-13dg-amendments-that-are-far-less-helpful-to-investors-than-originally-expected), `search`). Targets gained about 7% around the announcement in 2001-2006, with no reversal in the next year ([Brav and others 2008](https://doi.org/10.1111/j.1540-6261.2008.01373.x), `abstract`). That window starts 20 days **before** the filing, and prices start rising up to 10 days before it ([paper](https://law.duke.edu/sites/default/files/centers/gfmc/session_3/2_brav_et_al-hedge_fund_activism-2008.pdf), `search`). The copier gets less. I did not find a clean after-filing figure for 2024-2026. Evidence from 1,740 campaigns in 23 countries shows results depend on real outcomes such as takeovers, and that Japan disappointed ([Becht and others 2017](https://doi.org/10.1093/rfs/hhx048), `abstract`). There were 179 campaigns worldwide in the first nine months of 2026, down 7%. A record 31% were in Asia-Pacific ([Barclays](https://www.ib.barclays/investment-banking/shareholder-activism/q3-2026-shareholder-activism-m-and-a-demands-rise-as-activity-slows.html), Oct 2026, `search`) [F]. **Verdict: Weak.**

**Short interest.** The median S&P 500 stock had about 3.1% of its value sold short in mid-December 2026, against a 2.2% average ([Goldman via Tickmill](https://www.tickmill.com/blog/institutiional-insights-goldman-sachs-us-weekly-kickstart-141226), 14 Dec 2026, `search`) [E]. High total short interest predicted weaker markets in 24 of 32 countries, including out of sample ([2023 study](https://doi.org/10.1093/rapstu/raad007), `abstract`). For single stocks the cost kills the trade: 162 known long-short strategies earned 0.14% a month before borrow fees and **-0.01% after** ([Muravyev and others 2025](https://doi.org/10.1111/jofi.13501), `abstract`). On 11 December 2026 the SEC proposed dropping the planned short report for managers, Form SHO ([Sidley](https://www.sidley.com/en/insights/newsupdates/2026/12/sec-proposes-to-eliminate-form-sho-and-shift-short-position-reporting-obligations-to-broker-dealers), `search`) [F]. So the 13F's blind spot will probably stay. **Verdict: Weak as a warning, Fails as a retail short.**

**Options flow.** Stocks with low put-call ratios beat those with high ones by over 0.40% the next day and 1% over a week. But the ratios came from a special exchange dataset. The authors trace the effect mainly to **non-public** information, not to market inefficiency ([Pan and Poteshman](https://doi.org/10.3386/w10925), `abstract`). Signals built from public data also predicted returns ([paper](https://www.nber.org/papers/w10925), `search`), but I found no test after trading costs. Public "unusual options activity" feeds do not show who opened a trade or why. A study of retail trading in S&P 500 options that expire the same day estimates losses of about $241,000 a day, roughly 60% of it trading costs, for 2021-2023 ([Beckmeyer and others](https://www.tradicted.com/research/beckmeyer-0dte-2024/), `search`) [E]. **Verdict: Weak. Paid alert feeds: Untested, and costs alone are a high bar.**

## 5. Live copy funds: the strictest test

These include real delay and real fees.

| Fund | Copies | Period | Fund | S&P 500 with dividends | Reading |
|---|---|---|---|---|---|
| [NANC](https://indexes.ai/nanc-etf-alternative) | Democrats in Congress | 6 Feb 2023 to 30 Sept 2026 | 22.94% a year | 20.22% | Ahead 2.7 points to 30 September 2026. **The lead fell to roughly 1 point by year-end** [E] ([issuer](https://subversiveetfs.com/nanc/)) |
| [GOP, formerly KRUZ](https://subversiveetfs.com/gop/) | Republicans | Same | 17.9% | 20.2% | Behind 2.3 points |
| [GURU](https://www.globalxetfs.com/funds/guru) | Hedge fund 13Fs | June 2012 to 30 Nov 2026 | 11.69% | about 14.6% [E, mine] | Behind about 3 points a year for 14 years |
| [GVIP](https://www.etfrc.com/GVIP) | Goldman VIP list | 1 Nov 2016 to 30 Sept 2026 | 16.4% | about 15.6% [E, mine] | Slightly ahead. Its basket then fell much faster than the index in Q4, so the lead has probably gone [E] |
| [OMAH](https://www.sec.gov/Archives/edgar/data/0001722388/000199937126010336/vistashares-ncsr_022826.htm) | Berkshire's top holdings | 4 Mar 2025 to 28 Feb 2026 | 6.61% | 20.55% | Behind, but it sells options, so not a clean test |
| [COPY](https://longbridge.com/en/quote/COPY.US/ratings) | Insider buying plus cheap stocks | Dec 2024 to 23 Nov 2026 | 55.1% total | 40.2% total | Ahead. Under two years, and a global value fund |
| [ALFA](https://infomemo.theocc.com/infomemos?number=50975) | Hedge fund 13Fs | 2012 to Aug 2022 | not found | not found | **Closed** |
| [NFO](https://etf.com/sections/daily-etf-watch/invesco-shuttering-42-etfs-1b-assets) | Insider sentiment | to Feb 2020 | not found | not found | **Closed**, with $78.8m |
| [Direxion insider funds](https://www.financial-planning.com/news/direxion-shutters-three-etfs) | Insider sentiment | 2011 to 2020 or earlier | not found | not found | **Closed** |

All rows are `search`. My S&P figures use [monthly average prices plus dividends](https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv) (`full`), so allow about half a point of error.

**What the table says**
1. **Congress nets out to the index.** To 30 September 2026, NANC gained about 112% and GOP about 82%. Half in each gives 97%. The S&P 500 gave 96% [E, from the rates above]. By 30 November NANC was down to 93%. Most of its lead went within months, which is what noise looks like.
2. **NANC's lead looks like a technology tilt.** One comparison shows NANC behind the Nasdaq-100 fund QQQ in 2023 (22.8% against 35.8%) and 2025 (18.5% against 20.8%), and just ahead in 2024 ([PortfoliosLab](https://portfolioslab.com/tools/stock-comparison/NANC/QQQ), `search`). Another source gives NANC 20.8% for 2025, which would be level. If its tracking gap is about 6 points a year [G], a 2.7-point lead over 3.7 years has a t-statistic near 0.9. That is noise.
3. **The lead is unstable.** In 2026 to September, GOP made 22.2% against 12.8% for the index. The ranking of the parties flipped.
4. **Against the right rival, GVIP loses.** To 17 December 2026 its ten-year return was 14.06% a year, against 16.66% for a large-growth index ([Morningstar](https://www.morningstar.com/etfs/arcx/gvip/performance), `search`).
5. **Closed funds vanish from lists.** That makes the whole idea look better than it was.
6. **App claims are not proof.** Autopilot's "Pelosi Tracker+" reports +312.7% from January 2023 to 18 December 2026 ([company page](https://start.joinautopilot.com/strategies/pelosi-tracker-8735), `search`). That is self-reported marketing. One user who tracked real money for 18 months [trailed the S&P 500](https://www.kevinfinancialtutor.com/blog/autopilot-investment-review-18-month-results) (`search`).

## Early signals for 2027-2028

1. **Insider buying spiked in the November 2026 fall.** [F] for the spike, [G] that it means better 2027 returns. *Why it might be wrong:* insiders also bought early in 2008, and the market usually rises anyway.
2. **Record hedge fund crowding plus falling leverage.** [E] More sharp, shared falls in the same names are likely. *Wrong if:* the November selling already cleared the crowd.
3. **Less public data on shorts.** [F] proposal. [G] Paid data gains value. *Wrong if:* the SEC keeps a modified form.
4. **Congress data may shrink.** [G] A purchase ban would leave mainly sales, and the best-known filer is leaving. Copy funds may need a new story. *Wrong if:* bills stall again.
5. **More foreign insiders on Form 4.** [F] rule from March 2026. [G] A fresh dataset that few have tested. *Wrong if:* most countries get exemptions.
6. **Activism is moving to Asia.** [F] record 31% share. *Wrong if:* older Japanese evidence of weak outcomes still holds.
7. **AI tools read filings within seconds.** [G] The first-day gain on insider filings should shrink further. *Wrong if:* small-stock trading costs keep fast money out.

## Candidate predictions

Probabilities are judgement [G], with the reasoning shown.

| # | Prediction | Resolves with | Disproof | Chance and base |
|---|---|---|---|---|
| 1 | GURU's 2027 return (NAV, dividends included) is below the S&P 500 total return | Global X page and S&P data at 31 Dec 2027 | GURU equal or ahead | 65%. Long-run gap near -3 points; yearly noise near 7 points [G]. It won in 2025 |
| 2 | A 50/50 NANC and GOP mix, bought at the last close of 2026, ends 2027 within 5 points of the S&P 500 total return | Fund pages | Gap above 5 points either way | 70%. Gap was about 1 point in total over 3.7 years, but single years vary more |
| 3 | No law banning members of Congress from buying individual stocks is signed by 31 Dec 2027 | congress.gov | A signed law | 85%. Repeated bills, none enacted. The 2026 House vote lowers this from about 95% |
| 4 | S&P 500 stocks with two or more insider buyers in November 2026, bought the day after the last filing, have a **median** 12-month return no more than 2 points above the S&P 500 | Form 4 data and prices, Dec 2027 | Median lead above 2 points | 75%. The 2024-26 study had a negative drift, and a typical stock often trails the index |
| 5 | At least 10% of 2027 House and Senate trade reports include a trade disclosed after 45 days | Signal8 or a recount of official reports, Jan 2028 | Share below 10% | 70%. 2026 to date was 13.7%, a five-year high |
| 6 | New positions in the 31 Dec 2026 filings of the managers in section 1, bought on 17 Feb 2027 in equal amounts, are within 4 points of the S&P 500 on 17 May 2027 | EDGAR and prices | Average gap above 4 points | 57% (was 65%). One quarter's noise is about 5 points. The 13F placebo test found no clear effect. One quarter of noise can be large |

## Gaps

- No filing, fund or news page could be opened. Holdings tables need checking on EDGAR.
- Not found: aggregate insider ratios for Europe, the UK or Japan in late 2026; Lone Pine and Baupost totals; lifetime results for closed funds; a clean 2024-2026 return **after** 13D filings.
- No study found measures congressional leaders' trades from the filing date. This is the most useful missing test, and one person could do it with public data.
- No formal factor analysis of NANC or GOP was found, so the technology explanation is likely, not proven.
- Several 2026 studies are blogs, vendors or preprints. Vendors sell the data they test. Negative results may also suit authors who want attention.
- The best insider test covers only $30-500 million companies, and its cost figures are assumptions.
