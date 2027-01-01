# Batch 5: Politicians' trades, insiders and lobbying, by sector

Research date: 2027-01-01. Stream P. **P scores nothing and never qualifies a market** (`METHOD.md`). This file is context. It builds on `research/batches/05-disclosures.md`, where copying Congress **Fails** and insider buying is **Weak**.

Labels: [F] reported fact, [E] estimate, [G] judgement. Marks: `full` = data file opened and counted here; `abstract` = official abstract; `search` = search summary only.

These are legally required disclosures. A trade, a late report or a committee overlap is not evidence of wrongdoing. Nothing here is investment advice.

## Short answer

| Question | Answer | Verdict |
|---|---|---|
| Did Congress rotate into any sector in 2026? | No clear one. Most sectors had near-equal buys and sells. In every named sector except materials, more members were net sellers than net buyers | **No usable signal** |
| Do members trade mostly in what their committees oversee? | No more than chance: 26.3% of trades against 27.3% expected | **Fails** as a pointer |
| Which sectors did company insiders buy in late 2026? | Total buying is known: low in Q3, a jump in November. A clean sector split was **not found** | **Unknown by sector** |
| Which lobbying grew fastest in Q3 2026? | By issue: housing and fuel, gas and oil (both about +50%), foreign relations (+29%). By sector: construction (+9.9%), finance, insurance and property (+9.7%) | **Real, but shows who wants something** |
| Does lobbying predict where public money goes? | Weakly. Money also pulls lobbying in | **Weak** |

**Use for this project:** lobbying can show which fights a market faces. None of these series shows money arriving.

## 1. Limits to keep in mind

- **Delay [F].** Members of Congress report within 30 days of learning of a trade and within 45 days of making it. In reports published in 2026 the median delay was 28 days. 28.5% of rows came after 45 days, or 21.1% without the two largest filers (my count, `full`). Autumn trades are still arriving, so the second half is incomplete.
- **Ranges, not amounts [F].** 86% of 2026 stock rows are in the lowest band, $1,001-15,000. Dollar totals below use the middle of each band, so they are [E]. The true net figure could have either sign in nearly every sector.
- **Often not the member's own decision.** About 51% of the stock rows published in 2026 are marked as a spouse's and 17% as a child's. Only 6% are marked "self", 20% have no owner marked, and 7% are joint [F]. Many accounts are run by advisers. The filings do not reliably say which.
- **A few filers swamp the counts [F].** One House household made 36% of the published rows. One late catch-up report added 22%. So every table here leaves out those two filers.
- **Insider filings** are faster (two business days). Sales say little, because many are planned in advance or done for tax.
- **Lobbying reports** come out 20 days after each quarter. They give one total per client, not a figure per issue. Issue figures are always someone's model.

## 2. Congress by sector, trades made in 2026

My count, `full`. Data: the open [Congress Trading Monitor](https://github.com/kadoa-org/congress-trading-monitor) files (Kadoa, updated 1 Jan 2027, trades to 21 Dec 2026). It parses the official House and Senate reports. I did not open the official PDFs, and a parser can err. Senate paper reports are missing.

Rule: listed shares only, purchases and sales, trade date in 2026. Sector = S&P 500 label, or the SEC industry code for other firms. Defence and aerospace is split out. 552 of 4,689 rows had no sector match, many of them foreign shares or funds.

| Sector | Buys | Sells | Buy share | Net, mid-band [E] | Lowest to highest possible net | Members net buying / net selling |
|---|---|---|---|---|---|---|
| Technology | 536 | 533 | 50% | -$4.7m | -$17m to +$8m | 19 / 40 |
| Financials | 289 | 274 | 51% | -$5.2m | -$13m to +$3m | 17 / 35 |
| Industrials | 259 | 284 | 48% | +$1.1m | -$8m to +$10m | 15 / 24 |
| Health care | 235 | 218 | 52% | -$1.7m | -$6m to +$3m | 13 / 31 |
| Consumer discretionary | 216 | 210 | 51% | -$1.9m | -$7m to +$3m | 12 / 32 |
| Communication services | 131 | 135 | 49% | -$0.3m | -$4m to +$3m | 13 / 32 |
| Consumer staples | 113 | 122 | 48% | -$1.1m | -$3m to +$1m | 10 / 21 |
| Energy | 51 | 97 | 34% | -$2.1m | -$24m to +$20m | 9 / 15 |
| Materials | 85 | 46 | 65% | +$0.1m | -$1m to +$2m | 11 / 8 |
| Property | 71 | 47 | 60% | +$0.1m | -$1m to +$1m | 7 / 13 |
| Aerospace and defence | 48 | 42 | 53% | -$0.3m | -$1m to +$1m | 5 / 14 |
| Utilities | 32 | 31 | 51% | -$0.1m | -$1m to +$1m | 7 / 8 |
| **All, with unmatched** | **2,507** | **2,182** | **53%** | **-$13.9m** | -$90m to +$63m | 100 members |

**What it shows**
1. **Energy is the only large sector with a clear lean, and it is to selling.** Its dollar figure is two single trades in the $5-25 million band, one buy and one sale by different members. Without them the sum is small.
2. **Materials is the only sector with more net buyers than net sellers** (11 against 8). That gap is the size of chance.
3. **Defence has no buying wave**, although military budgets rose. From July to December there were 3 buys and 26 sales, with no member a net buyer. The sample is tiny.
4. **The second half leans to selling everywhere** (584 buys, 956 sales). A lean that covers nearly all sectors is about the market or personal reasons, not about one industry [G].
5. **2025 looked the same.** Buy shares ran from 37% to 49% in every named sector except "other". Sale-heavy reporting is the normal state.

**Trackers disagree, as expected.** [Lambda Fin](https://www.lambdafin.com/articles/congressional-stock-trading) (Oct 2025 to Feb 2026, `search`) has net selling in every large sector, led by financials at -$13.2m and technology at -$3.5m [E]. [Disclosed Capitol](https://www.disclosedcapitol.com/news/2026-07-18-congress-rotates-into-tech-and-financials-with-all-buys) (July 2026, `search`) repeatedly announced "rotation into tech, zero sells". One such post rests on three purchases in 14 days. Over ten years, purchase dollars roughly follow the market's own sector weights: energy 9.2% against 5.0%, health care 7.2% against 10.6% ([Quotelinks](https://ieee-dataport.org/documents/what-congress-trades-top-stocks-sectors-and-asset-types-2016-2026-dataset), Dec 2026, `search`) [E].

### Committee relevance

| Test | Result |
|---|---|
| Trades since January 2025 in companies that lobby on bills before the member's own committee ([Kadoa](https://github.com/kadoa-org/congress-trading-monitor), `full` for the result file) | 5,825 of 22,170 = **26.3%**. Expected if members traded like everyone else: **27.3%** |
| A looser industry match, all years ([Capitol Markets](https://capitolmarkets.org/research/congress-stock-trading), Dec 2026, `search`) | About 15% of 50,220 trades. No chance level given, so it cannot be judged |

My own check for 2026, average share of a member's trades (10 or more trades, current committees, `full`) [E]:

| Sector | Members on a relevant committee | Others | Gap against its error |
|---|---|---|---|
| Defence | 3.2% (7 members) | 1.6% (35) | 1.1 errors, not clear |
| Energy | 1.7% (6) | 3.1% (36) | -1.1, not clear |
| Financials | 6.6% (8) | 12.5% (34) | -2.5, **less** than others |
| Health care | 12.2% (9) | 8.0% (33) | 1.8, not clear |
| Technology | 24.4% (11) | 30.5% (31) | -1.0, not clear |

Five tests on few people. Pooled over all trades, defence reverses (0.5% against 1.9%). A few committees do stand above their chance level, such as Senate Commerce (40.9% against 23.4%, 149 trades). With over 30 committees, some will by luck. Overlap also tells us nothing about motive.

## 3. Executive branch and other countries

**US executive branch.** Officials file Form 278-T on similar deadlines. Kadoa holds 9,470 share purchases and sales made in 2026 by 16 people.
- **93% of the rows published in 2026 come from the president's filings.** Any "what the executive branch is buying" list is one portfolio. About 54% of its rows are buys, and no sector stands far out.
- The other 15 people show 93 buys and 576 sales. New appointees often have to sell to avoid conflicts (general knowledge, not checked per person). So heavy selling is expected and carries no sector view. Industrials look like net buying (+$41.5m) only because of one official's trades in one company.
- **Large gap [F]:** the ethics office lists 923 reports for 2026, but 838 must be requested one by one (`full`). The public picture is partial.
- A second open set, [Disclosed Capitol](https://github.com/disclosedcapitol/executive-branch-trades), has 37,350 rows for 36 people with trades (`full`). That is several times Kadoa's 16,414 for all years. The two do not agree, and I did not reconcile them.

**Elsewhere there is no like-for-like trade feed.**

| Place | What is published | Use for sectors |
|---|---|---|
| UK MPs | Holdings above 15% of a company or £70,000 ([UK Parliament](https://ukparliament.github.io/ontologies/meta/relational/register-of-members-financial-interests/commons/categories/category-7), `search`) | No trades, no small holdings |
| European Parliament | Yearly interest declarations, and assets at the start and end of a mandate ([oeil.europarl.europa.eu](https://oeil.europarl.europa.eu/oeil/en/procedure-document-summary/pdf?id=1757583), `search`) | No trade feed found |
| India, Lok Sabha | Asset declaration within 90 days of the oath ([Deccan Herald](https://www.deccanherald.com/india/401-lok-sabha-members-yet-2221309), `search`, old article) | Snapshot, late for many members |

No 2026 sector count for any of these was found.

## 4. Company insiders, second half of 2026

| Period | Measure | Value | Source |
|---|---|---|---|
| Q3 2026, all US | People buying their own shares | **1,290**, down 18% from 1,580 in Q2 | [Fortune / VerityData](https://fortune.com/2026/10/08/financial-insiders-stock-buying-slows-bank-earnings-q3/), 8 Oct 2026, `search` [F] |
| Q3 2026, **financials** | Same | **298**, described as a near 23-year low for financial executives | Same |
| Nov 2026, all US | Companies with a buyer | 585. Buyer-to-seller ratio 0.56, an 18-month high | [Bloomberg](https://www.advisorperspectives.com/articles/2026/11/30/insider-buying-stocks-18-month-high-november), 30 Nov 2026, `search` [F] |
| Nov 2026, all US | People buying | 1,029 at 620 companies, most since May 2023 | [Equibles](https://equibles.com/research/insider-buying-hit-its-highest-month-since-may-2023-as-ai-stocks-fell-in-november), `search` [E] |
| 2026, undated, **technology** | Executives in a large technology fund's companies buying over six months | 28, highest since 2010, double early 2026 | [Crypto Briefing on SentimentTrader](https://cryptobriefing.com/tech-insider-buying-record-xlk/), `search`, weak source [E] |

- November buying followed a fall led by AI shares. Named buyers included technology insiders. That fits "buying the dip in what fell most" [G]. It is not evidence that the sector's customers are spending more.
- 28 people is a small number. A "record" built on it can come from a handful of decisions.
- The Equibles page has a sector table, but its figures could not be read. **Sector split for November: not found.**
- A small sample I could count: Form 4 filings of 24 August to 4 September 2026 in the open [LuxAlgo set](https://github.com/LuxAlgo/market-trackers-data) (`full`). Companies with at least one open-market purchase: financials 70, health care 46, industrials 37, consumer discretionary 27, technology 24, property 21, energy 14, no match 44. Coverage of those two weeks is not proven. Small banks and biotech firms are also the most numerous listed companies, so the order mostly reflects how many firms exist [E]. That project's data stops on 7 September.

**Verdict: Weak.** Financials fell to a low in Q3 while technology reached a high. No study was found that turns this kind of gap into a forecast of sector growth. A Michigan finance professor told Fortune he was "very skeptical that this means anything".

## 5. Lobbying to Q3 2026

### Totals
| Measure | Value | Source |
|---|---|---|
| US federal, Jan-Sept 2026 | Nearly **$4.1bn**, on course for a record year | [OpenSecrets via Arkansas Advocate](https://arkansasadvocate.com/2026/11/15/congressional-lobbying-spending-hits-high-remains-on-pace-for-another-record-year/), 15 Nov 2026, `search` [F] |
| Q3 2026 | About **$1.3bn**, up 2.1% (+$26.8m), **down 1.8% after inflation** | Same. My check: $26.8m / 2.1% gives $1.28bn for Q3 2025 |
| Full year 2025 | $5.2bn (OpenSecrets) or $5.3bn ([Bloomberg Government](https://finance.yahoo.com/economy/policy/articles/bloomberg-government-annual-top-lobbying-130200379.html)) | `search` |

So lobbying overall is **flat in real terms**. The big jump was 2025.

### Fastest growing
| Topic | Growth, Q3 2026 on Q3 2025 unless stated | Source and quality |
|---|---|---|
| Housing (issue) | about **+50%** | [LegiStorm](https://www.legistorm.com/pro_news/4491/lobbying-surges-on-key-election-issues.html), autumn 2026, `search` [E]. **About a third of the rise is one trade group**, the Realtors |
| Fuel, gas and oil (issue) | about **+50%** | Same [E]. Small base, see below |
| Foreign relations (issue) | +29% | Same [E] |
| Construction (sector) | +9.9% | OpenSecrets, as above [F]. The summary did not state the period clearly. The dollar levels fit one quarter, so I read all four sector rows as Q3 |
| Finance, insurance, property (sector) | +9.7% | Same. The Realtors' rise of nearly 150% is probably part of this [G] |
| Lawyers and lobbyists (sector) | +8.1% | Same |
| Communications and electronics (sector) | +2.4%, $168m to $172m | Same, growth recomputed |
| Defence (sector) | +10%, **Q1** 2026 on Q1 2025. Later quarters not found | [Marketplace / OpenSecrets](https://www.marketplace.org/story/2026/05/15/defense-lobbying-surges-as-trump-looks-to-boost-military-spending), 15 May 2026, `search` [F] |
| Artificial intelligence (clients naming it) | **+22%** to 774 clients, Jan-Sept | [FourWeekMBA](https://fourweekmba.com/ai-774-clients-lobbied-on-ai-in-2026-up-22-microsoft-led/), `search`, blog count [E] |
| Pharma trade group PhRMA | -4.3% in Q3 **on Q2 2026**, second quarterly fall in a row | [Arkansas Advocate](https://arkansasadvocate.com/2026/11/15/congressional-lobbying-spending-hits-high-remains-on-pace-for-another-record-year/), `search`. The Q2 figure is $7.36m in the filing copy (`full`), which fits about $7.04m in Q3. Not a yearly change |

AI firms set records in Q3: Nvidia about $2.2m, Anthropic about $2.1m, OpenAI about $1.5m ([Bloomberg Government](https://news.bgov.com/bloomberg-government-news/realtors-top-k-street-spending-while-ai-companies-smash-records), 21 Oct 2026; [Zetik](https://www.zetik.com/news/article/story_id-p008-225958), `search`) [F]. Together that is about 0.4% of the quarter. Loud growth, small money. (This file was written with a model made by Anthropic.)

**Data centres and power.** Lobbyists naming data centres rose from 68 in 2022 to "more than 400" in 2025. The same report says +449%, which gives about 373, so its own figures do not match ([Public Citizen](https://www.citizen.org/article/generative-influence), Feb 2026, `search`, a campaign group). Utilities were on course for $150m in 2025, about +14% ([Bloomberg Government](https://news.bgov.com/artificial-intelligence/us-utility-lobbying-jumps-14-amid-ai-boom-clean-energy-turmoil), 2025, `search`). **No 2026 sector total for utilities, nuclear or oil and gas was found.**

### What the first-half filings show by size
My count of the LuxAlgo copy of Senate filings, Q1 and Q2 2026 (`full`). Each filing's total is split equally across its listed issues. Amended filings replace originals. This counts outside firms twice when a client also reports them in its own total: my sum is $3.28bn against roughly $2.8bn implied by OpenSecrets. **Use the shares only** [E].

| Issue | Share | Clients |
|---|---|---|
| Health | 8.4% | 2,823 |
| Federal budget | 7.8% | 5,200 |
| Tax | 7.7% | 2,415 |
| Trade | 6.3% | 1,919 |
| Defence | 6.0% | 2,851 |
| Medicare and Medicaid | 4.4% | 1,313 |
| Energy and nuclear | 4.3% | 1,643 |
| Finance | 4.1% | 997 |
| Housing | 1.2% | 591 |
| Fuel, gas and oil | 0.5% | 184 |

- The two fastest growing issues are small. Together they are under 2% of the total.
- **A junk entry matters.** One little-known body reported $20 million in each quarter, more than the US Chamber of Commerce. I removed it. Trackers that do not will show false "record" growth in several issue codes.
- **Rejected test.** I tried to get 2026 growth by sector from Kadoa's per-company lobbying figures. The total came out at -6%, while the published Q3 figure is +2%. Some firms show falls of over 90%, which points to name-matching gaps. I do not use it. The median of 469 firms is +1%, which fits "flat".

### European Union
- 173 companies and trade groups declaring €1 million or more spend **€381.75m** a year, €28m more than a year earlier (**+7.9%**, my calculation) and 50% more than in 2020 ([LobbyControl and Corporate Europe Observatory](https://www.lobbycontrol.de/wp-content/uploads/REPORT-LOBBY-LEAGUE_2026.pdf), June 2026, `search`). Self-declared, and published by campaign groups [E].
- **Technology** is largest at about €73m, nearly 60% above 2020. Finance follows at about €66.7m. Sources disagree on the order after that.
- **Defence:** budgets of the largest European firms grew about 40% from 2022 to 2023 ([EUobserver](https://euobserver.com/25249/the-eus-defence-splurge-a-gold-rush-for-arms-lobbyists/), `search`). No 2026 total was found. The budgets moved after the war began, alongside public money.

## 6. Does any of this predict public money or sector growth?

| Study | Finding | For or against |
|---|---|---|
| [Lobbying for government appropriations, 2023](https://doi.org/10.1111/1756-2171.12447), `abstract` | Lobbying raises US contract spending by $8.8bn a year (**3.2%**). Effect on **which firms win** and on their sales is small | Weak for |
| [Kang 2015](https://doi.org/10.1093/restud/rdv029), energy sector, `abstract` | Effect on whether a policy passes is real but "very small". Average return to the firms still above 130% | Good for the firm, poor as a forecast |
| [IMF paper 2019](https://doi.org/10.5089/9781498315241.001), `abstract` | After the 2013 budget cuts, firms **exposed to the cuts** kept or raised lobbying | Against. Lobbying can rise because money is **shrinking** |
| [Canada contracts, 2026](https://doi.org/10.1017/gov.2026.10067), `abstract` | The more an agency spends on contracts, the more it is lobbied | Money leads, lobbying follows |
| [Canada military, 2025](https://doi.org/10.1111/rego.12658), `abstract` | Firms with technical strengths lobby less than firms in more contested fields | Against |
| [Dynamics of firm lobbying, 2014](https://doi.org/10.1257/pol.6.4.343), `abstract` | Lobbying is persistent because starting is costly | New entrants may tell more than totals [G] |
| [Legislating Stock Prices, 2012](https://doi.org/10.3386/w18291), `abstract` | **Votes** of legislators whose home industries are affected gave over 0.9% a month after a law passed. A [digest](https://doi.org/10.2469/dig.v44.n1.9) says they may also predict industry sales | The best case for a sector signal. It uses votes, **not trades or lobbying**. Before 2012, and no later check found |
| [Captain Gains, 2025](https://doi.org/10.3386/w34524), `abstract` | After becoming leaders, members buy firms that receive more government contracts | For, but very few people and firm level |
| [Senator trading, 2025](https://doi.org/10.1007/s10551-025-06108-4), `abstract` | Senators' trades just before bill milestones, 2014-2021, earned abnormal returns | For, measured from the trade date, not the public filing |
| [Chen and Sacerdote 2026](https://doi.org/10.3386/w35041), `abstract` | Across all members 2012-2023, trades look like uninformed retail trading | Against, and the widest sample |
| [Aggregate insider trading, 2020](https://doi.org/10.1002/ijfe.2178), `abstract` | 32 countries, 2003-2017: links to later **market** returns in some places, including the US and India | Market level, not sector |

**Verdicts**

| Claim | Verdict |
|---|---|
| Congress trades show where government money will go | **Fails** for members as a group. **Untested** at sector level from filing dates |
| Lobbying growth predicts sector growth | **Untested** directly. Nearby evidence is **Weak** |
| Lobbying growth marks where a policy fight is under way | **Plausible** [G] |
| Insider buying by sector predicts sector growth | **Untested**. No study found |

**Simplest reading [G]:** public money and policy threats come first. Lobbying and headlines follow.

## 7. What the other streams can take from this

- **Housing and construction:** the lobbying is about laws under debate. It is not proof of building. Check spending and permits in streams C and G.
- **Oil, gas and permitting:** a policy push, from a small base. Members of Congress were net sellers of energy shares in the same year, so the P series do not even agree with each other.
- **Defence:** lobbying up, insider filings quiet, Congress not buying. Stream G has the real figure: contracts signed.
- **AI and data centres:** rising client counts also reflect **opposition** and rules, which is a risk to those markets.

## Gaps and weakest points

1. No sector split for insider buying in Q3 or November 2026.
2. OpenSecrets, Senate, House and SEC filing pages could not be opened. Q3 lobbying figures are `search`.
3. The sector counts rest on two volunteer or company data projects. Sector labels for smaller firms come from broad SEC codes, and some will be wrong.
4. I chose to leave out the two largest filers after seeing how large they were. With them, the buy share is 52% and energy still leans to selling (32%), while materials and property drop back to 53%, so their apparent lean is not robust.
5. Issue-level lobbying growth has one source (LegiStorm), which estimates it from the number of lobbyists on each issue.
