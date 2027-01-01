# Batch 3. Service sectors and microeconomics

Written 2027-01-01. Labels and verdicts follow `METHOD.md`: **[F]** fact, **[E]** estimate, **[G]** guess.

Source marks:
- `full` = I opened the data file.
- `abstract` = I opened only the paper's abstract (through the OpenAlex or arXiv interface). I did not check its methods or tables.
- `search` = I saw only a search summary. These numbers are not checked.

Almost every company and industry figure below is `search`.

## The short version

1. **Spending on services is growing fast. Hiring is not following it evenly.** AI is concentrated in a few firms' revenue, not in broad employment.
2. **The US and Europe have split.** US software job adverts rose 23% in a year. Germany's fell 18% to a record low.
3. **Young workers in AI-exposed US jobs have lost ground. Whether AI caused it is not settled.** Danish and Norwegian register studies find little or no effect.
4. **High demand does not mean rising pay.** US health care has some of the strongest job-advert levels and some of the weakest growth in advertised pay.
5. **Few popular signals beat a simple rival.** Layoff notices and likely-employer applications are the best supported. Some well-known industry forecasts for 2026 were far off within the year.

## A. Service sectors

**Scale.** Services were 65.9% of world output in 2024 and 50.6% of world jobs in 2025, up from 48.1% of jobs in 2015 [E, modelled for many countries]. In India services are 49.1% of output but 32.6% of jobs (2025). Source: World Bank API, [output share](https://api.worldbank.org/v2/country/WLD;IND/indicator/NV.SRV.TOTL.ZS?format=json&date=2015:2025), [job share](https://api.worldbank.org/v2/country/WLD;IND/indicator/SL.SRV.EMPL.ZS?format=json&date=2015:2025), read 2027-01-01, `full`.

**Trade.** Commercial services trade grew 14% by value in Q1 2026 and 10% in Q2. Computer services grew 18% and about 12% [F/E]. The WTO cut its 2026 volume forecast from 4.8% to 3.3% and expects 6.4% in 2027 [E] ([WTO, 2026-10-08](https://www.wto.org/english/news_e/news26_e/stat_08oct26_510_e.htm), `search`).

### Demand, prices, margins and who keeps the profit

| Sector | Demand and prices | Margins | Who keeps the profit [G unless marked] |
|---|---|---|---|
| Software | Gartner sees 14.6% growth to $1.68tn in 2027, with price rises doing much of the work [E] ([SaaStr on Gartner](https://www.saastr.com/gartner-sees-software-growing-14-6-to-1-68-trillion-in-2027-models-at-117-ai-app-platforms-at-39-and-price-increases-doing-a-lot-of-the-work/), Oct 2026, `search`) | Comparable sector margin not found | Firms that charge by usage. Spend on 22 seat-based tools was flat (-0.4%) at UK firms, autumn 2025 to autumn 2026 [F, one vendor's customers] ([Cledara](https://www.cledara.com/blog/saas-price-increases-2026-data), 2026, `search`) |
| Cloud | $167.7bn in Q3 2026, up 55%. Shares: Amazon 26% (was 29%), Microsoft 19% (20%), Google 16% (13%) [E, Synergy] ([summary](https://www.programming-helper.com/tech/cloud-computing-market-share-2026-aws-azure-google-cloud-analysis), Oct 2026, `search`) | AWS 38.7%, Google Cloud 36.2% in Q3 2026 [F] ([summary](https://sqmagazine.co.uk/aws-vs-azure-vs-google-cloud-statistics/), `search`) | The three largest owners. Depreciation is growing faster than it shows in margins today |
| AI services | Anthropic run rate about $81bn in late Oct 2026. OpenAI about $50bn, flat Sept to Nov. Not like for like: one counts sales through cloud partners, the other does not [F as reported] ([Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/openai-stalled-near-50-billion-123812026.html), Dec 2026, `search`) | Not found on a comparable basis | Compute owners first. Model makers' lasting margins are unproven |
| Cybersecurity | $247.5bn in 2026, $276.1bn in 2027, up about 11.6% [E] ([blog citing Gartner](https://softwarestrategiesblog.com/2026/12/28/security-spending-2027-categories-gartner-forecast/), 2026-12-28, `search`) | Not found | Platform vendors. CrowdStrike recurring revenue $6.26bn, up 27%, Oct 2026 quarter [F] ([TFIPOST](https://tfipost.com/2026/12/crowdstrike-vs-palo-alto-networks-which-cybersecurity-stock-leads-in-2026/), Dec 2026, `search`) |
| Telecom | Revenue per user fell from about $16 (2010) to under $9 (2025) while data per connection rose about twelvefold [E] ([GSMA](https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy/wp-content/uploads/2026/02/The-Mobile-Economy-2026.pdf), Feb 2026, `search`) | Capital spending about 16% of sales ([Omdia](https://omdia.tech.informa.com/om143142/atampts-investment-strategy-diverges-from-verizon-and-t-mobile-us), 2025 data, `search`) | Users and app firms, not network owners |
| Banking | US net income $84.8bn in Q3 2026, up 7.0% on a year. Loans up 7.5% [F] ([FDIC](https://www.fdic.gov/quarterly-banking-profile/quarterly-banking-profile-q3-2026), Nov 2026, `search`) | US return on assets 1.28%. Global return on tangible equity 11.8% in 2025, down from 12.4% ([McKinsey](https://www.mckinsey.com/industries/financial-services/our-insights/global-banking-annual-review?cid=soc-web), 2026-05-21, `search`) | Large banks. US community banks' profit rose 0.1% on the quarter |
| Insurance | Commercial prices fell 5% in Q3 2026, the ninth fall in a row. Property fell 10%; US casualty rose 6% [F] ([Marsh](https://www.marsh.com/en/corp/about/news/global-commercial-insurance-falls-5-percent-q3-2026.html), 2026-10-21, `search`) | Swiss Re expects returns to slide from a 14% peak [E] ([sigma](https://www.swissre.com/institute/research/sigma-research/sigma-2026-07-world-insurance.html), July 2026, `search`) | Moving from insurers to business buyers |
| Asset management | $147tn in 2025, up 11%. Markets made over 80% of revenue growth [E] ([BCG](https://www.bcg.com/press/28april2026-asset-management-shifts-growth), 2026-04-28, `search`) | About 30%, unchanged for 15 years | Index giants on volume, specialists on fees. Institutional fees fall about 3% a year |
| Payments | $2.6tn in 2025. Growth slowed to 3% from an 11% average [E] ([Payments Dive on McKinsey](https://paymentsdive.com/news/payments-income-bolsters-banks/832378), Sept 2026, `search`) | Visa about 60% operating margin (my sum: $7.26bn / $12.14bn, quarter to Sept 2026) ([summary](https://tickersage.com/stocks/v/earnings/q4-fy2026/), `search`) | Networks. Visa revenue grew 13% in a slowing market |
| US health care | $6.0tn in 2026, 18.7% of output [E] ([KFF/Peterson on CMS](https://www.healthsystemtracker.org/brief/how-much-is-health-spending-expected-to-grow/), 2026-10-22, `search`) | Median hospital 1.1% to 1.4%, year to date, autumn 2026 ([Becker's](https://www.beckershospitalreview.com/finance/historically-large-number-of-hospitals-in-the-red-as-financial-gaps-widen/), `search`) | The top hospitals: the gap between strong and weak was 19 points. UnitedHealth's operating profit was $6.6bn in Q3 2026, up from $4.3bn ([filing](https://www.sec.gov/Archives/edgar/data/0000731766/000073176626000255/earningsrelease3q26unh.htm), `search`) |
| Biotech | $138.9bn of deals in 2026 to September. Venture funding fell from $9.9bn in Q2 to $6.7bn in Q3 [F] ([J.P. Morgan](https://www.jpmorgan.com/content/dam/jpmorgan/documents/cb/insights/outlook/jpm-biopharma-deck-q3-2026.pdf), Oct 2026, `search`) | Most firms lose money. About 7.9% of Phase 1 drugs reached approval, 2011 to 2020 ([summary of BIO](https://intuitionlabs.ai/articles/clinical-trial-success-rates-by-phase), `search`) | Owners of approved or late-stage drugs |
| Education | US undergraduates up 0.6% in autumn 2026, computer science down 12.4% at four-year colleges [F, preliminary] ([Clearinghouse](https://nscresearchcenter.org/prelim-fall-enrollment-trends/), 2026-10-29, `search`) | 36% of English universities ran deficits last year ([PIE News](https://thepienews.com/ofs-english-universities-warned-of-over-optimism-as-a-third-face-deficits/), `search`) | Strong brands and professional courses |
| Law | Demand up 3.2% and standard rates up 6.6% at the median US firm, Q3 2026 [F] ([Thomson Reuters](https://www.thomsonreuters.com/en/institute/articles/lffi-q3-2026-analysis-price-or-people), 2026-11-03, `search`) | Profit per lawyer up 16% at the median top-50 firm | Partners at the top 50: rates up 10.7%, lawyers up 1.5% |
| Consulting and IT services | Accenture revenue up 5% in local currency, bookings up 4% [F, quarter to Nov 2026] ([release](https://www.morningstar.com/news/business-wire/20261217903480/accenture-reports-first-quarter-fiscal-2027-results), 2026-12-17, `search`) | 17.2% | Clients take much of the AI saving. Infosys cut its growth guide to 1–2%. TCS's chief executive spoke of "deflation" ([AIM](https://analyticsindiamag.com/it-services/ai-didnt-just-shake-indian-it-stocks-in-2026it-broke-its-business-model), `search`) |
| Engineering | Jacobs backlog $28.9bn, up 27% [F, fiscal Q3 2026] ([Construction Dive](https://www.constructiondive.com/news/jacobs-earnings-data-center-backlog-fiscal-q3-2026/827261/), `search`) | Jacobs' net income fell 24% that quarter | Specialists in power and data centres |
| Retail | Walmart sales up 5.2% and adjusted operating profit up 5.5%, but ad sales up 25% and membership fees up 17% [F, quarter to Oct 2026] ([TradingKey](https://www.tradingkey.com/news/earnings/262313079-), 2026-11-19, `search`) | Thin on goods, rich on ads and fees | Retailers big enough to sell ads |
| Travel | Airline passengers up 2.2% in 2027 [E]. Tourist arrivals up 1.3%, Jan to Sept 2026 [F] ([UN Tourism](https://www.untourism.int/news/international-tourism-grew-1-in-Jan-Sep-2026), Dec 2026, `search`) | Airline net margin 1.8% in 2026, 1.1% in 2027 [E] ([IATA](https://www.iata.org/en/pressroom/2026-releases/12-08-airline-margins-will-be-squeezed-in-2027/), 2026-12-08, `search`) | Fuel suppliers now. US hotels gain from almost no new supply (0.4%, CoStar, linked in section C) |
| Media, games, creators | Ads up 11% to $1.31tn in 2026; social is 34.5% [E] ([WPP Media](https://www.wppmedia.com/news/report-this-year-next-year-end-of-year-2026), 2026-12-07, `search`). Games $213.9bn, up 6.1% [E] ([on Newzoo](https://godisageek.com/2026/08/global-games-market-2026/), Aug 2026, `search`). US creator ads $43.9bn, up 18% [E] ([on IAB](https://ppc.land/iab-unites-three-ad-marketplaces-as-us-creator-spend-hits-44-billion/), 2026, `search`) | Netflix 34.6%, Q3 2026 ([filing](https://www.sec.gov/Archives/edgar/data/0001065280/000106528026000290/ex991_q326.htm), `search`) | Platforms. YouTube keeps 45% of long-video ad revenue ([summary](https://themoneybehind.com/how-youtube-pays-creators/), `search`) |
| Real estate | JLL: $235bn invested in Q3 2026, up 7%. Savills: $375bn, up 40%. They measure different things [E] ([JLL](https://www.jll.com/en-us/insights/market-perspectives/global), Nov 2026, `search`) | US office vacancy 19.8% ([Cushman](https://www.businesswire.com/news/home/20261013726318/en/Cushman-Wakefield-U.S.-Office-Recovery-Takes-Hold-as-Sublease-Space-Shrinks-and-New-Construction-Hits-Multi-Decade-Low), 2026-10-13) or 18.2% (CBRE), Q3 2026, `search` | Owners of the best buildings. Brokers on volume |
| Government and defence services | US federal jobs 2.67m, down 63,000 in a year [F, Nov 2026] ([BLS coverage](https://www.wichitaliberty.org/economics/november-2026-jobs-report-employment-situation/), Dec 2026, `search`) | Margins not found. Sales: Booz Allen -4% ([filing](https://www.sec.gov/Archives/edgar/data/0001443646/000162828026066971/bahexhibit991q2fy27.htm), quarter to Sept 2026); Leidos +7% ([GovCon Wire](https://www.govconwire.com/articles/leidos-q2-2026-earnings-results), Q2 2026), `search` | Firms on defence systems, not on advice |
| Eldercare and personal care | US senior housing 90.4% full in Q3 2026, the 21st quarterly gain. Rents up 4.6%, supply up 0.4% [F] ([summary of NIC MAP](https://www.elevyr.com/insights/senior-housing-occupancy-rates), Oct 2026, `search`) | Japan: a record 176 care-provider failures in 2025 ([on Tokyo Shoko Research](https://isvd.or.jp/en/columns/2026-03-09-care-worker-shortage-structure), 2026, `search`) | Property owners in private-pay housing. Providers with state-set prices are squeezed |

**Strongest measured change in these services:** Google Cloud revenue rose 103% (Q3 2026), but that includes other products, so it flatters cloud alone. The clearest broad change is AI use by EU firms with 10 or more staff: 13.5% in 2024, 20.0% in 2025, 32.5% in 2026 [F]. A change in industry codes makes the 2025 comparison an estimate ([Eurostat](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2), 2026-12-15, `search`). Use is not the same as benefit.

### Hiring: change in job adverts, year to 4 December 2026

I calculated these from Indeed's public files ([data](https://github.com/hiring-lab/job_postings_tracker), last day 2026-12-04, `full`) [F for Indeed adverts]. They cover adverts on one site, not hires.

| Field (% change) | US | UK | Germany | France | Canada | Australia |
|---|---|---|---|---|---|---|
| Software development | +23 | -3 | -18 | -10 | -10 | -14 |
| Banking and finance | +14 | -5 | -4 | -8 | +3 | +1 |
| Insurance | +3 | -8 | -19 | -25 | +11 | -14 |
| Legal | +6 | -3 | -4 | -24 | -3 | -10 |
| Accounting | -2 | -17 | -17 | -16 | +6 | -4 |
| Marketing | 0 | -17 | -19 | -23 | -9 | -2 |
| Customer service | +4 | -10 | -25 | -18 | +5 | -5 |
| Civil engineering | +6 | +34 | -10 | n/a | +47 | +32 |
| Nursing | +2 | -1 | -18 | -10 | -10 | +23 |
| Education | -5 | -19 | -18 | -26 | -2 | n/a |
| Hospitality and tourism | -2 | -16 | -23 | n/a | +11 | +4 |
| **Fields falling** | 9 of 47 | 35 of 49 | 36 of 45 | 34 of 34 | 12 of 47 | 16 of 47 |

Three readings:
- Europe's fall is broad. It hits nursing and teaching as well as software. That points to a weak economy more than to AI [G].
- The US software rebound starts from a low base. The index is 82 (February 2020 = 100), against a peak of 234 in February 2022.
- Secondary sites say most of the rebound is senior roles. I could not find the original data, so I give no number.

## B. Microeconomics

### Pricing power and concentration
- **The famous US markup result is in dispute.** The 2017 draft by De Loecker and co-authors put markups at 18% over cost in 1980 and 67% later ([NBER 23687](https://doi.org/10.3386/w23687), 2017-08, `abstract`). A 2025 comment says the method dropped 27% of the data. With all data, the rise comes almost entirely from finance and insurance firms ([NBER 34513](https://doi.org/10.3386/w34513), 2025-11, `abstract`).
- **A different method still finds a rise.** US consumer-product markups rose about 30% from 2006 to 2019. The authors credit lower costs and less price-sensitive buyers, not mergers ([JPE](https://doi.org/10.1086/735510), 2025-02-24, `abstract`).
- **Europe:** the top four firms' share of an average industry rose from 26% (2000) to 31% or 32% (2019). OECD pages give both figures ([one of them](https://t4.oecd.org/sti/competition-and-market-dynamism.htm), `search`). My view [G]: pricing power is real but sits in a minority of firms.

### Switching costs
Across ten US subscription services, customers forgetting to cancel raised seller revenue by 14% to over 200% [E]. The evidence is good: cancellations jump when a bank card is replaced ([NBER 31547](https://www.nber.org/papers/w31547), 2023-08, later in the AER, `search`). This is a profit source that regulators can take away.

### Productivity gaps
Small and medium firms had only 65% of large firms' labour productivity in 2024, and the gap has widened in most OECD countries since 2013 [E] ([OECD](https://www.oecd.org/en/publications/oecd-compendium-of-productivity-indicators-2026_734a5e68-en.html), 2026-06, `search`). AI use is uneven in the same way: 70.8% of large EU firms against 28.8% of small ones (Eurostat, 2026, `search`).

### Wages
- **Advertised pay, year to November 2026** (three-month average): US 2.7%, UK 3.6%, euro area 3.0%, Japan 4.0%. Two years earlier: US 3.4%, UK 6.4% ([Indeed](https://github.com/hiring-lab/indeed-wage-tracker), `full`) [F].
- **US by field:** therapy 0.4%, medical technicians 1.6%, nursing 1.7%; management 3.6%, customer service 3.3% (same source, `full`). Yet therapy adverts stand at 198 and physicians at 200 on the 2020 = 100 index. My guess is that state and insurer payment limits hold pay down [G].
- **Tightness:** OECD countries had 0.3 vacancies per unemployed person in Q1 2026, against 0.5 in late 2019 ([OECD](https://www.oecd.org/en/about/news/press-releases/2026/07/oecd-job-markets-remain-strong-but-real-wages-are-lagging.html), 2026-07, `search`).
- **New against experienced:** unemployment among recent US graduates was 5.2% in Q3 2026, down from about 5.6% in Q2. But 42.5% work in jobs that do not usually need a degree ([report on NY Fed data](https://www.fingerlakes1.com/2026/11/10/college-graduate-unemployment-eases-but-many-still-work-in-jobs-that-dont-require-degrees/), 2026-11-10, `search`).

### Is AI removing entry-level jobs? Both sides

| Evidence for | Evidence against |
|---|---|
| **US payrolls (ADP).** Workers aged 22–25 in exposed jobs are 19% below where less-exposed peers imply, June 2026. It was 15% a year before. The authors call this descriptive, not causal ([Stanford](https://digitaleconomy.stanford.edu/news/canariesaug26/), 2026-08-12, `search`) | **Denmark.** Surveys tied to official job records rule out effects above 2% on pay or hours two years after ChatGPT ([NBER 33777](https://doi.org/10.3386/w33777), 2025, later revised, `abstract`) |
| **US state records.** From Q4 2022 to Q4 2025, jobs at ages 22–24 fell 27.0% in computer services and 19.4% in consulting. Total jobs there changed -4.2% and +1.3% ([paper](https://doi.org/10.3390/soc16110376), 2026-11-02, `abstract`) | **Same paper.** Young jobs grew in law offices and engineering. It does not say how much AI caused |
| **Texas graduates.** Majors 10 points more exposed had 10% lower first-year earnings ([Dallas Fed 2642](https://doi.org/10.24149/wp2642), 2026-11-24, `abstract`) | **Norway.** No robust job loss among exposed young workers to March 2025. Faking an earlier start date gives bigger "effects", a sign of older trends ([paper](https://doi.org/10.65864/8a4auliirt), 2026-06-16, `abstract`) |
| **41 countries.** In affiliates of AI-adopting firms, senior jobs are 6.7% higher and the junior share falls ([Chandar and Klein Teeselink](https://digitaleconomy.stanford.edu/publication/how-does-ai-change-labor-demand), Nov 2026 draft, `search`) | **Same paper.** The fall in junior *numbers* is 2.5% and not statistically significant |
| **US résumés.** Adopting firms cut junior hiring; senior jobs held ([SSRN 5425555](https://doi.org/10.2139/ssrn.5425555), 2025, `search`). Adopters chose to adopt, so firms may differ in other ways | **US adverts.** The fall for exposed jobs began before ChatGPT. Junior and senior adverts moved together ([NY Fed](https://libertystreeteconomics.newyorkfed.org/2026/05/do-job-postings-show-early-labor-market-effects-of-ai/), 2026-05-14, `search`) |

A further check found earlier US recessions caused similar relative falls for young workers ([arXiv 2603.05565](https://doi.org/10.48550/arxiv.2603.05565), 2026-03, `abstract`).

**At the task level** the evidence is stronger. An AI assistant raised the output of 5,172 support agents by 15%, most for beginners ([QJE](https://doi.org/10.1093/qje/qjae044), 2025-02-04, `abstract`). But 2025 trial developers were 19% slower with AI, and the tester says its 2026 follow-up is unreliable ([METR](https://metr.org/blog/2026-02-24-uplift-update/), 2026-02-24, `search`).

**My verdict [E]:** beginners in software and consulting in the US have clearly lost ground. AI is a plausible part of the cause. The size of its share is unknown, and the effect has not been shown across whole economies.

### Firm entry, failure and small firms
- **Entry:** the US had 513,508 business applications in November 2026. 2026 is a record year. But only 27,360 are expected to become employers within a year, about 5% (my sum) [F/E] ([Census coverage](https://qncnews.com/2026/12/12/us-business-applications-rise-2-5-per-cent-in-november-as-year-total-passes-prior-record/), 2026-12-12, `search`).
- **Survival:** of US workplaces opened in March 1994, 79.6% lasted one year. Of those born in 2013, 34.7% were open in 2023; in the information sector it was 29.1% ([BLS](https://www.bls.gov/opub/ted/2024/34-7-percent-of-business-establishments-born-in-2013-were-still-operating-in-2023.htm), 2024, `search`).
- **Failure:** German insolvencies rose 9% to about 26,200 in 2026, the most since 2012 [E] ([Creditreform report](https://live.euronext.com/en/financial-news/german-corporate-insolvencies-hit-highest-2012), 2026-12-08, `search`). In England and Wales the yearly rate fell to 49.3 per 10,000 firms from 52.9 ([gov.uk](https://www.gov.uk/government/statistics/company-insolvencies-november-2026/commentary-company-insolvency-statistics-november-2026), Dec 2026, `search`).
- **US small firms:** optimism fell to 95.2 in November 2026. A net 34% plan price rises and a net 15% plan to hire. Labour quality is the top problem ([NFIB report](https://piedmontcrescentcapital.com/wp-content/uploads/2026/12/2026-12-08_NFIB_Small_Business_Optimism_November_2026.pdf), 2026-12-08, `search`).

### Licensing
Across 44 countries, licensed workers earn 6% to 19% more than similar unlicensed ones. Coverage runs from about 14% of workers in Denmark to over 40% in India and South Africa [E]. This is a link, not proof of cause ([NBER 35424](https://doi.org/10.3386/w35424), 2026-07, `abstract`). One US study says letting doctors use out-of-state licences raised the share of people with a personal doctor by 6.0 points ([NBER 34030](https://doi.org/10.3386/w34030), 2025-07, `abstract`).

## C. Do the signals predict anything?

| Signal | Claim and horizon | Track record | Rival to beat | Verdict |
|---|---|---|---|---|
| Layoff notices (WARN) | US unemployment and private jobs, months ahead | Improved simulated real-time forecasts ([JAE](https://doi.org/10.1002/jae.3032), 2024, `abstract`). Effect size not seen | Model without notices | **Weak, promising**: one research team |
| Likely-employer applications | US jobs over 12 months | Improved a job forecast, mainly after 2009 and 2020 turning points ([NBER 33224](https://doi.org/10.3386/w33224), 2024-12, `abstract`) | Standard monthly indicators | **Weak, promising**: one team, strongest near turning points |
| All business applications | New firms | About 5% become employers within a year | Likely-employer series | **Fails** as a count of real firms |
| Layoff announcements (Challenger) | Layoffs, a quarter ahead | Statistically leads official layoffs, but does not reliably precede recessions ([Econbrowser](https://econbrowser.com/archives/2026/02/layoff-announcements-do-they-lead-layoffs), Feb 2026, `search`) | Jobless claims | **Weak** |
| Firm job adverts | Future sales and profit | Advert changes go with later performance ([Management Science](https://doi.org/10.1287/mnsc.2019.3450), 2020, `abstract`) | Last year's sales growth | **Weak**: effect after costs not found |
| Sector job-advert trend | Next 3 and 12 months of adverts | My test, below | No change | **Weak** |
| Hiring plans (Manpower, NFIB) | Hiring next quarter | No accuracy study found. [Manpower's](https://www.staffingindustry.com/news/global-daily-news/company-growth-fuels-global-hiring-optimism-for-q1-2027) world reading for Q1 2027 is strong (+31%), while US jobs fell 6,000 in November 2026 (`search`) | Last quarter's hiring | **Untested** |
| Google searches for jobs | US jobs, 1 to 12 months | Explained 29% to 62% out of sample, 2004–2019 ([JBES](https://doi.org/10.1080/07350015.2020.1791133), 2020, `abstract`). No post-2020 test found | Macro models | **Weak** until repeated |
| Earnings-call tone | Returns over months | 2.03% a month, S&P 500, 2015–2025 ([arXiv 2604.13260](https://export.arxiv.org/abs/2604.13260), 2026, `abstract`). One unreviewed paper, one time split | Earnings surprise, costs | **Weak** |
| Changes in annual-report wording | Returns over the next year | Up to 1.88% a month, 1995–2014 ([NBER 25084](https://doi.org/10.3386/w25084), 2018, `abstract`) | The usual decay: returns fall 58% after publication across 97 signals ([JF](https://doi.org/10.1111/jofi.12365), 2016, `abstract`) | **Weak** |
| App downloads, phone and web data | This quarter's sales | Phone-based sales measure earned 3.4% at results ([NBER 22366](https://nber.org/papers/w22366), 2016, `search`). [App-download studies](https://www.aeaweb.org/conference/2025/program/paper/tsKtGb3z) agree in direction (`search`) | Analyst forecast | **Weak to promising** for estimating sales; **Weak** for trading, as decay is untested |
| Price-rise plans (NFIB) | Inflation, next months | NFIB's own in-sample fit of 0.57 ([note](https://www.nfib.com/?p=50495), old, `search`) | Last quarter's inflation | **Weak** |
| Patents | Firm growth | Patents valued by stock reaction track firm growth, 1926–2010 ([QJE](https://doi.org/10.1093/qje/qjw040), 2017, `abstract`) | Simple patent counts | **Weak**: explains more than it forecasts. AI patents and papers: **Untested** |
| Industry forecasters | This year's growth | See below | Last year's growth | **Weak** |

**Industry forecasts moved a lot during 2026** [F, all `search`]:
- US hotel revenue per room: 0.6% at the start of the year, then 2.8%, 4.4% and 5.9% ([CoStar via Hotel Dive](https://www.hoteldive.com/news/costar-tourism-economics-raise-us-hotel-performance-outlook-2026/827318/) and [Q4 update](https://www.costar.com/products/str-benchmark/resources/data-insights-blog/us-hotel-forecast-assumptions-q4-2026)).
- World advertising: 8.9% in June, 11% in December (WPP Media, linked in section A).
- World services trade volume: cut from 4.8% to 3.3% (WTO, October), which it blames mainly on the Middle East conflict.

So treat every 2027 forecast in this file as a wide range, not a point.

**My test of sector job-advert trends** [E]. I fixed the rule before looking. *If a field's adverts moved X% over the last period, will they move the same way next period?* Data: Indeed, six countries, 34 to 49 fields each, June 2022 to December 2026. I ran 24 comparisons: two horizons, six countries, and two rules (assume the full trend continues, or half of it). The rival was "no change".

| | 3 months ahead (17 dates) | 12 months ahead (6 overlapping dates) |
|---|---|---|
| Full trend beat "no change" | 0 of 6 countries | 3 of 6 |
| Half trend beat "no change" | 3 of 6, one tie | 4 of 6, one tie |
| Does it pick which fields do best? (correlation within a date) | -0.22 to +0.12 | -0.11 to +0.35 |

Adverts drift with the whole economy. Past trends say almost nothing about *which* field will do best. Limits: few independent dates, mostly one long decline, and data that may have been revised later.

**Contradictions to keep in view**
- US firms blamed AI for 142,393 announced job cuts in January to November 2026, about 21% of the total. Yet total announced cuts *fell* 41% ([on Challenger](https://www.4cornerresources.com/job-market-news/challenger-november-job-cuts-75321-2026/), 2026-12-03, `search`). Firms choose the reason they give.
- In cybersecurity, 63% of respondents report staff shortages while 25% report layoffs ([ISC2](https://www.isc2.org/Insights/2026/12/5-takeaways-from-the-2026-isc2-cybersecurity-workforce-study), Dec 2026, `search`). A "shortage" in a survey is not an open job.

## D. Early signals for 2027–2028

1. **A thinner supply of new programmers meets recovering US demand** [E]. US four-year computer science enrolment fell about 8% and then 12%. If US adverts keep rising, beginners' prospects could improve by 2028. *May be wrong if* AI removes the beginner work itself.
2. **Consulting and IT services keep growing more slowly than AI spending** [E]. Gartner puts IT services at 4.9% growth in 2027, against 15% for all IT ([Gartner](https://www.nasdaq.com/press-release/gartner-forecasts-worldwide-it-spending-grow-15-2027-totaling-735-trillion-2026-10-21), 2026-10-21; [services figure](https://www.growin.com/blog/it-services-spending-in-2027-cto-guide/), `search`). *May be wrong if* firms need far more help to install AI.
3. **AI skills become an ordinary line in US job adverts** [F trend]. The share mentioning AI went from 2.6% to 4.3% to 8.1% over the two years to 30 November 2026 ([Indeed](https://github.com/hiring-lab/ai-tracker), `full`). *May be wrong because* a mention is not a real requirement. Canada's jump to 20% looks odd and may reflect a few large advertisers.
4. **Insurance prices approach a floor** [E]. The quarterly fall eased from 6% to 5%. *May be wrong if* capital stays plentiful; a large disaster could turn prices overnight.
5. **Eldercare property tightens while care providers fail** [E]. Supply grows 0.4% against demand of 2.4%. *May be wrong if* high rents push families away or building restarts.
6. **Cloud margins meet rising depreciation** [G]. The big cloud owners are spending far more on equipment than they yet charge against profit. Those charges arrive in 2027–2028. I have not checked the size in filings. *May be wrong if* revenue keeps growing above 50%.
7. **Advice sold by the hour splits in two** [G]. Top law firms raise prices; mid-tier IT outsourcers cut them. *May be wrong if* clients bring legal work in-house with AI.

## E. Candidate predictions

Chances are my judgement, based on the stated base rate.

| # | Prediction | Chance | Base rate or reasoning | Resolves from | Wrong if |
|---|---|---|---|---|---|
| S1 | Indeed's US software advert index is above 82.0 on 2027-12-03 | 60% | Yearly change was positive on only 26% of days since mid-2023, but it is now +23% and rising | Indeed GitHub file, first version after 2027-12-10 | Index is 82.0 or lower |
| S2 | Germany's software index is below 46.5 on 2027-12-03 | 65% | Yearly change was negative on every day since June 2023. A small rebound from a record low would break it | Same | Index is 46.5 or higher |
| S3 | Preliminary autumn 2027 data show US four-year undergraduate computer science enrolment down at least 5% | 80% | Falls of 8.1% and 12.4%. Smaller intakes work through for years | National Student Clearinghouse, about Oct–Nov 2027 | Fall under 5%, or a rise |
| S4 | Stanford's latest reading published by 2027-12-31 puts the gap for exposed workers aged 22–25 at 19% or more | 56% (was 62%) | Widened from 15% to 19% in about a year, but young graduate unemployment is easing | Stanford Digital Economy Lab page | Gap under 19%. Void if the method changes |
| S5 | Marsh's global commercial price index falls in Q3 2027 compared with a year earlier | 84% (was 78%) | Nine falls in a row, after seven years of rises. Direction rarely changes | Marsh, about Oct 2027 | Zero or a rise |
| S6 | US senior housing occupancy (31 main markets) is at least 91.0% in Q3 2027 | 91% (was 80%) | 21 quarterly gains in a row; 88.7% a year earlier, so it needs +0.6 points after a year of +1.7 | NIC MAP, about Oct 2027 | Under 91.0% |

S1 and S2 both depend on the wider economy, so they are not independent bets. Indeed revises its history, so compare both dates inside one file version.

## F. Gaps

- **Not opened:** company filings, BLS pages, the Stanford, OECD and NBER full texts. The network blocked them.
- **Not found:** pay growth for job switchers against stayers; any accuracy study of Manpower or NFIB hiring plans; a study of how earnings-call signals have decayed; causal evidence on licensing and prices since 2025; comparable software and AI-services margins; 2026 enrolment in Canada and Australia; five-year survival for the newest US firms.
- **Thin:** Africa, Latin America and South-East Asia. Sector evidence here leans on the US and Europe.
- **Conflicts left open:** real estate volume (JLL against Savills); top-four share in Europe (31% or 32%); hospital margins for September 2026 (1.1% or 4.4%, probably different measures).
- **Best next check:** rerun the job-advert test against official employment by sector. That would show whether adverts predict jobs, not just more adverts.
