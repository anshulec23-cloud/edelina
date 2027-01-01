# Batch 1. Which skills are truly scarce in rising fields

Written 2027-01-01. Labels: **[F]** fact, **[E]** estimate, **[G]** guess. Marks: `full` = opened, `abstract` = abstract only, `search` = search summary only, so weaker. Scoring rules are in `METHOD.md`.

## Short version

1. **No skill is shown to be scarce on every count.** Counting only signs about the skill itself (pay, open jobs, slow supply): 3 of 29 have two signs, 14 have one, 12 have none. The three are power-system engineering (German data), nuclear work (US data) and data-centre electrical work. All three rest on broad groups, not single jobs. [E, my scoring; corrected after the attack]
2. **"Not tested" does not mean "not scarce".** Eight skills, among them GPU kernels, GNC and power electronics, **could not be tested**: I found no neutral data, mostly recruiters' claims. They may well be scarce. Only four have evidence pointing against a shortage or pointing both ways: chip verification, penetration testing, regulatory affairs and biologic drug manufacturing.
3. **Where evidence exists, employers usually lack experienced people, not beginners.** Medical physics had 277 candidates for 181 training places in 2025 [F]. Air traffic control had 106,500 applicants in 2017-2022, of whom about 2,300 were certified or still training [F]. Citadel had about 115,900 applicants for 350 internships [F].
4. **Official shortage lists have been getting shorter.** Germany went from 183 occupations in 2023 to 157 in 2025, and software development dropped off [F].
5. **Famous shortage claims often fail on pay or on job counts.** US cybersecurity adverts fell 26% in January-September 2026 [F; counted by a cyber recruiting firm; below 2024 as well as the unusually strong 2025; not compared with a second count]. Several "gaps" count ideal staffing, not open jobs.
6. **Shortages end, and late arrivals pay for it.** US petroleum engineering degrees peaked in 2017, three years after oil prices fell [F].
7. **AI is changing demand, but the best comparisons disagree.** Writing and translation freelance work fell 20-50% against the expected trend [E]. Norway's records show almost no gap between exposed and other jobs [E].

## How to tell a real shortage

- **Economists look at pay first.** If firms truly cannot find people, they bid pay up. A standard book on this is Barnow, Trutko and Piatak ([2013](https://doi.org/10.17848/9780880994132), `abstract`).
- **Employer complaints are weak evidence.** Peter Cappelli reviewed US claims and found "very little evidence consistent with the complaints" ([NBER 20382](https://doi.org/10.3386/w20382), 2014, `abstract`; old).
- **Australia splits shortages by cause.** One cause is a "suitability gap": enough qualified people apply, but employers reject them, often for lack of experience ([Jobs and Skills Australia](https://www.jobsandskills.gov.au/sites/default/files/2026-10/2026_osd_report.pdf), Oct 2026, `search`).
- **The UK Migration Advisory Committee** warns that data can hide local shortages. It still cut its list: 28 occupations recommended, against 52 on the interim list, for 18 months from 1 January 2027 ([summary](https://www.lewissilkin.com/insights/2026/08/04/migration-advisory-committee-recommends-slimmed-down-temporary-shortage-list-102nfz2), Aug 2026, `search`). Engineering technicians are on it. I could not open its pay and vacancy tables.
- **Germany scores six indicators**, including how long jobs stay open. It found 157 shortage occupations in 2025, 163 in 2024 and 183 in 2023, and no proof of a general labour shortage ([employment agency](https://statistik.arbeitsagentur.de/DE/Statischer-Content/Statistiken/Themen-im-Fokus/Fachkraeftebedarf/Fachkraefteengpassanalyse/Fachkraefteengpassanalyse.html), 2026, `search`).
- **A trap.** "81,000 electricians short a year" is often quoted from the US labour bureau. That bureau projects *openings*, mostly replacing people who leave. An opening is not a shortage. [From background knowledge; the bureau's page would not open]

## The score table

One point each: **a** pay rising faster than general pay, or a measured premium. **b** jobs open longer, or many vacancies per jobseeker. **c** small or slow supply, with a number. **d** at least one of a-c rests on a source that does not sell training, recruiting or lobbying for the field.

I applied this strictly. Employer surveys, staffing targets and raw advert counts earn no **b** point. A recruiter's pay figure earns **a** only if it has a comparison. Other scorers could move many rows by one point.

**Read this before using the table (added after the attack).** Point **d** describes the *source*, not the skill, and as used here it mostly doubles one point from a neutral source. So **do not use the totals as a league table**; count the signs a, b and c. Point d was also applied unevenly. Treated evenly, power-system engineering reaches 3 and nuclear drops to 2, so one judgement decides which comes first. Where a row says "Claimed", read it as one of these:
- **Evidence against or mixed (4):** chip verification, penetration testing, regulatory affairs, biologic drug manufacturing.
- **Not tested, no neutral data found (8):** power electronics, transformer winding, gas-turbine service, chip-plant technicians, GPU kernels and compilers, industrial control security, GNC, explosives.
- **One weak sign (2):** automation and controls, ship officers.

The points for chip design, trading research and aircraft maintenance are generous; a strict reader would give each 1 or less.

 "Gate" entries are background knowledge, not checked, unless linked.

### Energy, grid and materials

| Skill | a b c d | Evidence | Who is short | Gate |
|---|---|---|---|---|
| **Nuclear plant operation and engineering** | 1 0 1 1 = **3 by the written rule; 2 if d is applied evenly** | **a** US nuclear utility pay rose 2.7% after inflation in 2025, against 1.5% nationally [F] ([energy department](https://www.energy.gov/ne/articles/4-workforce-trends-nuclear-energy-2026), 2026, `search`). **b** Only a survey: 65% of employers report some difficulty ([coverage](https://www.mychesco.com/a/news/national/u-s-energy-jobs-fell-1-in-2025-as-grid-hiring-grew/), 2026, `search`). **c** 454 bachelor's, 267 master's and 208 doctoral degrees in 2022, the most doctorates since 1966 [F] ([ORISE](https://orise.orau.gov/stem/reports/ne-brief-84-2022-data.pdf), 2024, `search`, old) | Not separated. The pay covers all utility staff; the degrees cover engineers only, not plant operators. The pay source is the government office that promotes nuclear power | Operator licence; often citizenship or vetting |
| **Grid protection and power-system engineering** (relays that cut off faults) | 0 1 1 0 = **2 Possibly** | **b** German energy and electrical engineering: 238 open jobs per 100 unemployed in Q3 2026, down from 271 [E] ([engineers' association](https://idw-online.de/de/news879664), 2026, `search`). **c** Germany expects over twice as many electrical engineers to retire in 2027 as graduate [E] ([VDE](https://www.vde.com/de/presse/pressemitteilungen/erholung-am-arbeitsmarkt-elektroingenieure), Jul 2026, `search`). **d** Both come from engineers' associations, though the ratio is built from federal job records; counted evenly, d would be 1. This covers a broad group. **Protection work itself is not tested** | Likely experienced; adverts ask for 10+ years (one advert) | Degree; licence for some posts |
| **Civil engineering** (added after the attack; not one of the 29) | 0 1 - - = at least one sign | **b** Germany: 318 open jobs per 100 unemployed in Q3 2026, the highest of all engineering groups ([engineers' association](https://idw-online.de/de/news879664), 2026, `search`). Adverts up over 5% in the US, Britain, Canada and Australia (own data below). **c** Not searched | Not separated | Degree; licence for some work |
| **Power line work** | 0 0 1 1 = **2 Possibly** | **a** Mixed: new utility deals of about 4% a year ([PECO](https://whyy.org/articles/peco-strike-ends-tentative-agreement/), 2026), but 2% in a [California contract set in 2022](https://ibew1245.com/2022/05/23/outside-line-agreement-ratified/) (`search`). **c** Training takes 3.5-4 years, and retirements outpace new trainees ([labour department](https://www.apprenticeship.gov/sites/default/files/DOL_IndFactsheet_Energy_20260319.pdf), Mar 2026, `search`) | Experienced | Apprenticeship; no degree |
| **Data-centre electrical work** | 1 0 1 0 = **2 Possibly** | **a** Data-centre sites pay about 32% more than other building work [E] (a hiring firm's figure, [coverage](https://www.insurancejournal.com/news/national/2026/07/08/876657.htm), Jul 2026, `search`). **c** 4-5 year apprenticeship (`search`). My own data below shows all-construction advertised pay only 0.1 points above general | Experienced. Training classes are small: one New York local planned 25 places ([state notice](https://dol.ny.gov/news/rochester-electrical-jatc-lu-86-1), 2026, `search`) | Apprenticeship, state licence |
| **Power electronics** (converters, inverters) | 0 0 0 0 = **Claimed** | Trade-show and maker claims. One site says 100-200 US and European doctorates a year, with no second source ([mgrid](https://mgrid.org/2026/02/28/the-solid-state-transformer-industry-faces-a-trained-engineer-shortage-that-will-bottleneck-2026-2028-production-ramp/), Feb 2026, `search`) | Unknown | Usually a degree |
| **Large-transformer winding** | 0 0 0 0 = **Claimed** | One worker said it took about a year to settle in ([WSJ copy](https://www.itiger.com/news/2592936785), `search`). One California advert offered $17 an hour (`search`). Low offered pay is not what a fierce shortage looks like, but it is one advert | Experienced [G] | None formal |
| **Gas-turbine field service** | 0 0 0 0 = **Claimed** | "37% of firms find installation and repair hiring very difficult", no primary source ([newsletter](https://antonios-newsletter-aff62c.beehiiv.com/p/a-ticking-clock-the-skilled-workforce-shortage-threatening-the-gas-turbine-industry), `search`) | Unknown | Travel, maker training |
| **Mining engineering** (not AI) | 0 0 1 1 = **2 Possibly** | **c** 14 US programmes graduated 162 students in 2023, against 400-600 wanted a year [E] ([National Academies workshop](https://www.nationalacademies.org/read/27733/chapter/2), 2024, `search`). Other counts run to 300. **a** No pay evidence found | Graduates | Degree |

### Chips, software, AI and trading

| Skill | a b c d | Evidence | Who is short | Gate |
|---|---|---|---|---|
| **Analogue and digital chip design** | 1 0 0 1 = **2 Possibly** | **a** Taiwan, 2026: digital design median pay up 22% in a year to NT$1.63m; analogue up about 10% to NT$1.71m [E] (job board [104](https://blog.104.com.tw/?p=230311), 2026, `search`). **d** A Taiwan government survey also names these as the most lacking ([study](https://ws.ndc.gov.tw/001/administrator/18/relfile/6037/9935/2718b9b0-256a-4dc2-9244-d6624e1e20c7.pdf), Dec 2025, `search`). Generous: the pay point itself is the job board's | Not separated | Usually a master's |
| **Chip verification** (proving a design works before it is made) | 0 0 0 0 = **Claimed** | The author of the main industry study says the data do *not* support a simple "shortage of verification engineers" story ([Siemens](https://blogs.sw.siemens.com/verificationhorizons/2026/09/08/the-2026-functional-verification-study/), Sep 2026, `search`) | Unknown | Degree |
| **Chip-plant technicians and equipment service** | 0 0 0 0 = **Claimed** | Forecast gaps of 67,000 to 157,000 come from industry bodies and consultants ([SIA](https://www.semiconductors.org/chipping-away-assessing-and-addressing-the-labor-market-gap-facing-the-u-s-semiconductor-industry/), `search`). Forecasts are not vacancies | Technicians, if anyone | Short certificate |
| **GPU kernel and compiler performance** (making chips run code fast) | 0 0 0 0 = **Claimed** | Base pay adverts of $152,000-299,000 at NVIDIA ([example](https://jobs.anitab.org/companies/nvidia/jobs/102366746-senior-ai-compiler-engineer-algorithms-and-code-generation), 2026, `search`). No fair comparison group. "Scarcest talent in AI" comes from a [recruiting vendor](https://www.herohunt.ai/blog/how-to-recruit-gpu-kernel-engineers-2026/) | Experienced: one post asks 5+ years | None formal |
| **Machine-learning engineering and AI research** | 1 0 0 1 = **2 Possibly** | **a** AI skills carried a 23% advert-pay premium in 11 million UK adverts, 2018 to mid-2024 [E] ([paper](https://arxiv.org/abs/2312.11942), `full` for this figure). Against: a pay site reportedly says the premium has stopped growing, on a tiny sample ([report](https://letsdatascience.com/news/levelsfyi-tells-lds-the-ai-pay-premium-has-stopped-growing-a893d96e), 2026, `search`) | Experienced | None formal; research posts favour a record |
| **Penetration testing and general security work** | 0 0 0 0 = **Claimed** | US penetration-tester adverts fell 45.9% in January-September 2026 [F] ([on CyberSN](https://www.infosecurity-magazine.com/news/cybersecurity-job-postings-fall/), 2026, `search`) | Not beginners | Certificates; clearance in defence |
| **Security of industrial control systems** | 0 0 0 0 = **Claimed** | Surveys show more attacks: 34% of sites, from 22% ([SANS](https://www.sans.org/white-papers/sans-2026-state-of-icsot-security-survey-insights-industrial-cybersecurity-crossroads), Nov 2026, `search`). No pay or hiring data found. SANS sells training | Unknown | Plant experience |
| **Trading research** | 1 0 0 1 = **2**, but *seats* are scarce | **a** London accounts show £4.55m average cost per head at one firm (`research/batches/07`, `search`). Against: about 115,900 applicants for 350 internships ([Fortune](https://fortune.com/2026/06/11/115k-young-people-applied-citadel-internships-350-made-cut-acceptance-rate-0-36/), Jun 2026, `search`) | Proven people; beginners queue | No licence; extreme selection |
| **Automation and controls engineering** | 0 1 0 0 = **1 Claimed** | **b** 72 days to fill controls posts in 2025 (staffing firm), against 54-56 days for other jobs in a [Randstad study](https://www.supplychain247.com/article/skilled-trades-shortage-ai-supply-chain-labor-gap/big_data) (`search`, different sources) | Unknown | Often no degree |

### Defence, aerospace and sea

| Skill | a b c d | Evidence | Who is short | Gate |
|---|---|---|---|---|
| **Guidance, navigation and control (GNC)** (steering rockets and aircraft) | 0 0 0 0 = **Claimed** | "20-40% more" comes from a jobs blog with no method ([zerogtalent](https://zerogtalent.com/blog/aerospace-engineer-salary-2026), 2026, `search`) | Cleared, experienced [G] | US export rules, clearance; about 100,000 cases pending in Jan 2026 ([Amtec](https://www.amtec.us.com/blog/aerospace-defense-workforce-report), `search`) |
| **Explosives and propellant engineering** | 0 0 0 0 = **Claimed** | Several policy papers call the workforce "greying". None I saw gave a count ([Forecast International](https://dsm.forecastinternational.com/2026/06/24/the-energetics-bottleneck-threatening-u-s-munitions-production/), Jun 2026, `search`) | Experienced [G] | Citizenship, clearance |
| **Submarine welding and shipyard trades** | 0 0 1 1 = **2 Possibly** | **a** The US audit office says pay has *not* been competitive ([report copy](https://news.usni.org/2026/12/22/gao-report-on-navy-submarine-construction), Dec 2026, `search`). **c** One yard lost 50-60% of first-year staff ([hearing](https://news.usni.org/2025/03/11/pay-number-one-issue-in-growing-u-s-shipbuilding-workforce-panel-tells-hasc), 2025, `search`) | Experienced. Partly a pay problem | Citizenship |
| **Aircraft maintenance** | 1 0 0 1 = **2 Possibly** | **a** American Airlines mechanics got 12-15% at once, then 3% a year ([Dallas News](https://dallasnews.com/business/airlines/2024/10/30/american-airlines-mechanics-fleet-workers-ratify-27-month-contract-extension), Oct 2024, `search`; one contract). The audit office said in 2020 that data on this workforce were incomplete ([GAO](https://www.gao.gov/products/gao-20-206), `search`) | Not separated | Mechanic licence |
| **Ship officers**, gas carriers above all | 1 0 0 0 = **1 Claimed** | **a** Senior officer pay up 5-8% on 2025 (a crewing firm, [Seatrade](https://www.seatrade-maritime.com/crewing/seafarer-dissatisfaction-grows-despite-rising-wages), `search`). Shipowners' bodies model a gap of 39,100 officers, from 26,240 in 2021 ([BIMCO](https://www.bimco.org/news-insights/press-media/press-releases/2026/0625-workforce-report/), Jun 2026, `search`). The closest case below the line | Officers. Ordinary crew are in *surplus* by 56,890 | Sea time, exams, medical |
| **Air traffic control** | 0 0 1 1 = **2 Possibly** | **c** 2% of applicants succeed [F] ([GAO](https://www.gao.gov/blog/while-thousands-applied-become-air-traffic-controllers-theres-still-shortage-we-looked-why), `search`). Certified staff are 1,536 below target. The target itself was cut from 14,633 to 12,563 ([AIAA](https://aiaa.org/2026/05/18/faa-lowers-air-traffic-controller-staffing-goal-amid-modernization-push/), May 2026, `search`) | Certified people, not applicants | US citizenship, age limit, medical, aptitude |

### Health, biotech and insurance

| Skill | a b c d | Evidence | Who is short | Gate |
|---|---|---|---|---|
| **Medical physics** (checking radiation treatment) | 0 0 1 1 = **2 Possibly** | **c** 164 new US certificates in 2024, against an estimated 180-270 retirements [E]. **a** Fails over time: pay for doctorate holders rose 33% in 2010-2024 while prices rose 45% [F]. All from [Chung and Munley](https://doi.org/10.1002/acm2.70938), Dec 2026, `full`. The authors are physicists arguing for higher pay | Certified people. 348 registered, 277 took part, 171 matched in 2025; 10 of 181 places stayed empty | Graduate degree, residency, board exam |
| **Geriatric medicine** | 0 0 1 1 = **2 Possibly** | **c** About 70% of US training places filled in 2022-23. **a** Fails: about $20,000 *less* pay than general internists ([health journalists](https://healthjournalism.org/blog/2026/07/what-to-know-about-the-geriatric-workforce-shortage/), Jul 2026, `search`) | New doctors avoid it | Medical licence, fellowship |
| **Anaesthesia doctors** | 0 0 1 1 = **2 Possibly** | **c** US projection: supply falls from 95% of need in 2025 to 86% in 2037. *Nurse* anaesthetists head for a 14.4% surplus ([study](https://doi.org/10.1213/ANE.0000000000008328), Sep 2026, `abstract`) | Specialists | Long medical training |
| **Regulatory affairs** (getting drugs and devices approved) | 0 0 0 0 = **Claimed** | The "12% more with our certificate" figure comes from the body that sells it ([RAPS](https://www.raps.org/career-and-resources/research-reports/scope-of-practice-report.html), 2024, `search`) | Recruiters say experienced | Usually a science degree |
| **Biologic drug manufacturing** | 0 0 0 0 = **Claimed** | Massachusetts added only 238 such jobs after two years of falls ([WBUR](https://www.wbur.org/news/2026/08/25/massbio-industry-2026-snapshot-jobs-funding), Aug 2026, `search`) | Unknown | Certificate or degree |
| **Actuarial work** (pricing insurance risk) | 0 0 1 1 = **2 Possibly** | **c** Attempts at the first two US exams roughly halved in a decade [F] ([Oliver Wyman](https://www.oliverwyman.com/en/insights/actuary-versus-data-science/), `search`, date not seen). No pay growth found | 5-15 years' experience, say recruiters | Exams over several years |

## My own data check: job adverts and advertised pay

**Method.** I wrote the rule at the top of [`scarcity_indeed.py`](../tests/scarcity_indeed.py) before running it. Earlier research had already shown some of these numbers, so the US result was partly foreseeable. Output is in [`scarcity_indeed.txt`](../tests/scarcity_indeed.txt). Data: Indeed's public files ([adverts](https://github.com/hiring-lab/job_postings_tracker) to 4 Dec 2026, [pay](https://github.com/hiring-lab/indeed-wage-tracker) to Nov 2026), `full`.

**Adverts are not vacancies.** One advert can cover many posts or none. Pay by field exists only for the US, in 19 broad fields, with no engineering or software. So this cannot test most skills above.

**The test finds busy fields, not scarce skills.** Its main rule passes cleaning, loading and food service, and for three of the eight passes the pay gap is 0.1 points or less.

| Variant | Rule | Result |
|---|---|---|
| V1 | Adverts up and pay up, 12 months | 14 of 19 US fields: too loose to be useful |
| **V2 (main)** | Adverts up, pay rising faster than the US average (2.7%) | 8 of 19: management, production, customer service, installation and repair, food, cleaning, construction, loading |
| V3 | Adverts up over 5%, pay over 0.5 points above average | 2 of 19: management, production and manufacturing |
| V4 | V2, with adverts over 24 months | 6 of 19 |
| V5 | Adverts up in at least 4 of 6 countries (no pay data) | 13 of 53, including electrical, mechanical, industrial and civil engineering |
| V6 | V5 with a rise over 5% | 5 of 53: architecture, civil, electrical and industrial engineering, security |

- **Engineering adverts jumped in the US**: mechanical +46%, industrial +44%, electrical +37% in a year [F]. Germany was nearly flat (-1% to +3%).
- **Nursing and therapy fail the pay test.** Therapy adverts are about twice the 2020 level, yet pay rose only 0.4% [F].
- **The signal fades fast.** A run of months passing V2 lasts 4 months in the middle case; the longest was 23. That is field data, not proof about any one skill.
- **Back-test, 2021-2026.** After passing V2, pay was still above average a year later 77% of the time, against 62% for fields with good pay growth but no advert rise. But V2 fields started with a bigger pay lead (1.6 points against 0.6). So I cannot say that adverts add anything.

I fixed one counting bug after the first run. No rule changed.

## Shortage claims that failed or shrank

| Claim | What checking shows | Verdict |
|---|---|---|
| **"Millions of unfilled cyber jobs"** | The 4.8 million figure is a gap against ideal staffing. Its publisher says it does not count open jobs ([report](https://assured.co.uk/2024/isc2-workforce-gap-metric-infuriates-cybersecurity-pros-as-jobs-prove-hard-to-find/), 2024, `search`). US adverts fell 26.4% to 235,786 in January-September 2026, a four-year low. 2025 was unusually high | Failed as a job count |
| **General STEM shortage** | Shortage in some areas, glut in others ([Xue and Larson](https://pmc.ncbi.nlm.nih.gov/articles/PMC5800410), 2015, `full`). It named US-citizen doctorates in nuclear and electrical engineering as short, and biology as crowded. Old | Too broad to be true |
| **Truck drivers** | Claimed by the trade body since the late 1980s. Economists found the market works about as well as similar ones ([Burks and Monaco](https://doi.org/10.21916/mlr.2019.5), 2019, `abstract`; conclusion `search`) | Mostly pay and conditions |
| **Data scientist** | Adverts reported down 49% from peak ([secondary](https://www.webpronews.com/tech-job-postings-plunge-56-as-ai-demand-surges), 2025, `search`). Indeed says junior and senior tech adverts fell alike | Faded |
| **Prompt engineer** | 72 of 20,662 sampled adverts in April 2025 ([paper](https://arxiv.org/abs/2506.00058), `abstract`) | Never a large job |
| **Blockchain developer** | Crypto adverts rose about 804% in two years, then fell 64% in 2023 ([on Indeed data](https://www.peoplematters.in/?p=39052), `search`) | Boom and bust |
| **Nurses** | Need may be real, yet US advertised pay rose 1.7%, below average (my data) | Employers are not bidding pay up |

## How long shortages last, and how supply answers

Training takes years. So students react to today's pay and arrive after it has changed. Economists call this the **cobweb** pattern. Richard Freeman applied it to US engineers in 1948-1972 ([1976](https://doi.org/10.1177/001979397602900204), `abstract`) and to lawyers ([1975](https://doi.org/10.2307/1923998), `abstract`).

- **Do students look ahead?** A German study of engineers fits only if students look *backward* at pay ([Neugart](http://hdl.handle.net/10419/43938), 2000, `abstract`). Ryoo and Rosen found the opposite: a model with partly *forward-looking* students fits US engineers reasonably well. They add that subsidies to build talent ahead of demand are misplaced unless governments forecast better than the market ([2004](https://doi.org/10.1086/379946), `abstract`). A Canadian study using their method found the market gets 80% of the way to balance in about 2-8 years, plus four years of study ([2006](https://doi.org/10.22004/ag.econ.273581), `abstract`).
- **Petroleum engineers.** US enrolment peaked at 11,474 in autumn 2014, as oil prices crashed. Degrees peaked at 2,550 in 2017, then were projected at 980 for 2020. Supply lagged prices by about 2.5 years ([SPE](https://jpt.spe.org/dramatic-enrollment-shifts-plague-petroleum-engineering-programs), `search`).
- **Dot-com programmers.** New US computing majors halved, from 15,958 in 2000 to 7,915 in 2007. Degrees kept rising until 2003-04, three years after the crash ([CRA](https://cra.org/crn/2008/03/enrollments_and_degree_production_at_us_cs_departments_drop_further_in/), 2008, `search`).
- **Software again.** The US advert index fell from 234 in February 2022 to 67 in December 2025, then recovered to 82 (Indeed, `full`) [F].
- **Law graduates.** I found only the recovery: a record 84.3% of the 2024 class got jobs needing a law licence ([NALP](https://taxprofblog.aals.org/2025/08/01/nalp-class-of-2024-had-highest-employment-93-percent-in-history/), `search`). Its publisher had feared that class was too large.
- **Turbine engineers.** I searched for job cuts after 2002 and 2017 and found nothing usable.

**Who gained?** In Brazil's oil boom, only highly educated people hired at the *start* kept higher pay. Most later entrants ended worse off than matched workers elsewhere ([Katovich and others](https://doi.org/10.1086/736752), 2025, `abstract`). In US STEM work generally, the early pay advantage of applied degrees falls by more than half in ten years, as skills go out of date ([Deming and Noray](https://doi.org/10.3386/w25065), 2018, `abstract`).

## Is AI changing which skills are scarce?

| Study | Comparison | Finding |
|---|---|---|
| [Freelance platform](https://doi.org/10.1016/j.jebo.2024.106845), 2025, `abstract` | Skills AI can replace, against others | Replaceable work down 20-50%. Machine-learning programming up 24%. Within skills that AI supports, demand for *beginners* fell. Total demand on the platform rose |
| [595 US firms](https://arxiv.org/abs/2503.09212), 2025, `abstract` | Jobs using generative AI, against others | Demand for social skills fell 3.4%; thinking skills held steady. This goes against the popular "soft skills win" claim |
| [Norway](https://docs.iza.org/dp18767.pdf), 2026, all private jobs, `abstract` | Most against least exposed jobs, Oct 2022 to Feb 2026 | +0.1% against +0.3%: almost no gap. For young workers, an "imprecise zero" |
| [Beijing adverts](https://arxiv.org/abs/2605.25505), 2026 preprint, `abstract` | Areas more or less exposed | Advertised pay stalled where exposure was high |

Evidence on young US workers is in `research/batches/03` and is disputed. New AI job titles are growing from almost nothing: "AI security engineer" adverts rose 268%, to just 2,409 (CyberSN, above).

## What this does and does not say

- **Safest reading [G]:** scarce means "already certified or experienced, in a field with a slow gate". The hard part is getting through the gate.
- **A high score is not a career tip.** It says nothing about fit, nationality or timing. For many of these jobs, citizenship decides first.

## Gaps

- **Blocked:** full US, UK and Australian official reports, the energy agency's 2026 report, the US labour bureau and German job-level tables. Most table entries are `search`.
- **Not found:** how long jobs stay open, by skill, from a neutral source; pay premiums for protection engineering, verification, kernels or GNC against a fair comparison; anything good on India, or on China's skill shortages.
- **Bias:** evidence is mainly US and German. I chose the 29 skills, and other choices would change the counts. The list missed civil engineering, the engineering group with the highest German ratio. Cost and length of each gate were mostly not collected.

## Candidate predictions

| # | Prediction | Chance [G] | Settles | Source | Wrong if |
|---|---|---|---|---|---|
| A1 | Germany's official analysis for 2026 lists 157 or fewer shortage occupations | 60% | By Dec 2027 | Federal employment agency | 158 or more |
| A2 | German energy and electrical engineering still has over 200 open jobs per 100 unemployed in Q3 2027 | 75% | By Feb 2028 | VDI/IW engineering monitor | 200 or fewer |
| A3 | US production and manufacturing advertised pay still grows faster than the US average in November 2027 (base rate 77%) | 72% | Jan 2028 | Indeed wage tracker, 3-month average | Equal or slower |
| A4 | US cybersecurity adverts for January-September 2027 stay below the 320,210 counted for the same months of 2025 | 85% (was 80%); easy, because 2025 was unusually high | By Dec 2027 | CyberSN | 320,210 or more |
