# F. Media, games and education
Written 2027-01-01. Searches run: about 80, plus 5 kinds of database pull.

Most news, regulator and university sites are blocked here, so almost everything is `search` (a search summary seen, page not opened). `data` rows are my own pulls. Several rows rest on trade blogs; those are flagged.

> **Corrected after the attack** (`../attack/F.md`). Chances marked "now" replace the scout's. Final grades are in `../attack/ANSWERS.md`.
> **Paper counts.** OpenAlex rebuilt its index in November 2025, so raw counts before and after are not alike. Counts in vetted journals only are in `../data/papers_core_recheck.csv`. Every rise that was recounted kept its direction there, but most were smaller.

---

## F1. Many licensing and admission exams are leaving the home and going back to test rooms
**Claim.** Professional, licensing and admission bodies that moved exams into people's homes after 2020 are now ending or freezing that option, mostly citing cheating and leaked questions. The exits began in 2024. Most IT certificates, and by one vendor's account most US insurance programmes, still allow home exams. **Stage:** early. **Proposed grade:** A, cut to B by the attack.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Policy (professional) | ACCA (accountants, worldwide) ended general remote exams from March 2026. The Institute of Internal Auditors ended online proctoring (remote watching) in 2025. A clinical chemistry board went centre-only from February 2026 | [The Accountant](https://www.theaccountant-online.com/news/acca-scrap-remote-exams-2026/); [IIA FAQ](https://www.theiia.org/globalassets/site/chapters/caribbean/bahamas/online-proctoring-termination-faqs.pdf); [ABCC](https://abclinchem.org/exam-guidelines/); `search` |
| Policy (regulators) | At least 14 US states stopped home exams for at least some insurance licences: Florida, Texas and Louisiana in 2024; Illinois, Maine, Michigan and Colorado in 2025; Nebraska in March 2026. Also in 2026: Ohio (13 March), North Dakota (24 April), New Hampshire (6 July, suspended), Massachusetts (22 July), California (no new bookings after 6 November; adjusters and analysts may still test at home). Indiana's notice is undated | [California notice](https://www.insurance.ca.gov/0200-industry/0110-whats-new/upload/Notice-End-Online-Remote-Proctored-Producer-and-Bail-Agent-License-Examinations-2.pdf); [Massachusetts](https://www.mass.gov/info-details/insurance-licensing-examinations-and-continuing-education); [Indiana](https://secure.in.gov/idoi/important-notices-producer-and-adjuster-licensing-division-2021/); `search` |
| Users (admission) | LSAT, the US law school test: 39% sat it at home in August 2025; centres became the default from August 2026. Takers did not fall: 27,648 in August (26,559 a year before) and 28,700 in October (26,838) | [ABA Journal](https://www.abajournal.com/news/article/lsat-moves-in-person-in-august-after-china-cheating-scandal) and prep-site volume counts, `search` |
| Natural experiment | Mexico's UNAM ran its entrance exam fully remotely for the first time, for nearly 160,000 people. Top scores went from 0.9% to 5.5%. About 58,000 were told to re-sit in person | [Cybernews](https://cybernews.com/ai-news/exam-ai-supervisor/), Aug 2026; [Gaceta UNAM](https://www.gaceta.unam.mx/la-unam-da-a-conocer-los-resultados-del-examen-de-control-presencial/), 28 Aug 2026; `search` |
| Policy (nursing, visas) | The US critical-care nurses' body froze several exams after questions leaked, and suspended live remote supervision with no end date (Nov-Dec 2026). Australia has refused home English tests for visas since 7 August 2025 | [AACN notice](https://www.aacn.org/newsroom/2026-aacn-certification-testing-temporarily-suspended); [AACN FAQ](https://www.aacn.org/newsroom/certification-exam-administration-faq-2026); `search` |
| Sales | Duolingo's home English test earned $9.85m in Q3 2026 against $9.65m, up about 2%. Flat, not falling | [Duolingo 10-Q](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026069692/duol-20260930.htm), `full` (revenue note only) |
| Papers | Little support. "Oral exam" and similar phrases: 16.6 per 100,000 articles in 2025, 18.7 in 2026 (incomplete year). PubMed is flat: 228, then 212 | OpenAlex and PubMed, `data`, 1 Jan 2027 |

**Compared with what.** In August 2024, 43 US states still offered home insurance exams ([ThinkAdvisor](https://thinkadvisor.com/2024/08/15/all-states-should-offer-online-life-agent-exams-industry-groups-say)). The test firm PSI, which sells the service, said in February 2026 that most of its insurance clients still do. TOEFL, CompTIA, Microsoft, Google Cloud, ISACA and the US tax agent exam still allow them.
**Who disagrees.** The UK Home Office. Its tender for a visa English test, reported at £816m, asks for a [fully remote service](https://www.find-tender.service.gov.uk/Notice/001247-2026), though a minister reportedly said in November that in-person tests must play a key part.
**Best rival explanation.** Organised theft of questions, not AI. The LSAT case was blamed on a cheating ring. Either way the decision is the same.
**Test.** Between 1 January and 31 December 2027, at least three more national certifiers, state regulators or universities with over 10,000 candidates a year publish an end to general home exams, and neither ACCA nor LSAC brings theirs back. Any state regulator counts, whatever its size; partial exits do not. **Now 88%** (was 80%). Basis: US states alone have supplied several exits a year since 2024. This tests whether exits go on, not whether home exams shrink overall.
**Watch next.** The UK visa test award; UNAM's 2027 format; seat shortages and fees at test centres.

---

## F2. A person's age is becoming a setting on the phone
**Claim.** Age checks are moving from single apps to the app store and operating system, which pass an "age signal" (an age bracket, not a birth date) to every app that asks. **Stage:** early. **Proposed grade:** A.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Policy, in force | Texas's app store law has applied since 4 June 2026. The US Supreme Court declined to block it on 6 July | [The Hill](https://thehill.com/policy/technology/5956536-supreme-court-texas-app-store-law/), `search` |
| Policy, in force | California's law starts **today**. Older accounts have until 1 July 2027. Utah follows on 6 May and Louisiana on 1 July 2027. Alabama's law starts today but is not being enforced yet. California's rule relies on the age a person states, not on proof. No court case against it was found; the November 2026 suits attack a different law, AB 1709 | [Security Boulevard](https://securityboulevard.com/2026/12/app-store-age-laws-what-changes-on-january-1-2027/), Dec 2026; [PPC Land](https://ppc.land/california-gets-apples-age-checks-on-january-1-alabama-gets-a-pause/); `search` |
| Policy, outside the US | Brazil's child safety law makes stores and operating systems supply age signals. Its regulator has monitored Apple, Google and Microsoft since 10 June 2026 | [DataGuidance](https://www.dataguidance.com/news/brazil-anpd-begins-monitoring-app-stores-and-operating), `search` |
| Products shipped | Apple shares age bands for new California accounts from today; Google's age tool is mandatory there from January | [PPC Land](https://ppc.land/california-gets-apples-age-checks-on-january-1-alabama-gets-a-pause/), `search` |
| Code in use | One add-on that reads these signals had 920,059 downloads in a month (`expo-age-range`); three more had over 100,000 each (122,209; 113,083; 100,861). Automated downloads inflate this | npm search "age signals", `data`, 1 Jan 2027 |
| Code | New public GitHub projects matching "age verification": 300 in 2025, 741 in 2026. Per million new projects: 5.2, then 7.6 | GitHub search, `data` |
| Papers | "Age verification" or "age assurance": 1.2 per 100,000 articles in 2024, 4.1 in 2026 (incomplete year) | OpenAlex, `data` |

**Compared with what.** Texas and California hold roughly a fifth of the US population (from memory, not looked up). At first the duty mostly covers new accounts. No count of accounts checked was found.
**Who disagrees.** Apple opposed California's law over privacy, and the trade group CCIA is suing Texas on free speech grounds. The digital rights group EFF opposes age gates in general. Google and Meta backed California's version; [Biometric Update](https://www.biometricupdate.com/202509/california-law-puts-age-checks-on-devices-raising-beef-between-big-tech-hollywood) (`search`).
**Best rival explanation.** This is only the well-known under-16 social media ban by another route. Partly true. The difference is scope: a signal reaches games, shops and chat apps too.
**Test.** On 31 December 2027, California's age-signal duty is in force, with no court order blocking it for the whole state. **Now 85%** (was 75%). Basis: no suit was found, Google and Meta backed the law, and an appeals court said Texas was [likely to win on the merits](https://reason.com/volokh/2026/06/05/texas-age-verification-parental-consent-requirements-for-app-stores-likely-constitutional-fifth-circuit-holds/). Risks: a late free speech suit or a federal law that overrides states.
**Watch next.** The Fifth Circuit's full ruling on Texas; Brazil's first fines, possible in 2027; the proposed EU KIDS Act, which reportedly includes operating-system signals.

---

## F3. The degree now travels more than the student
**Claim.** On the definition used since 2019/20, more people now study for UK degrees outside the UK than foreign students study inside it, mostly through partner colleges, and campuses are opening where students live. **Stage:** climbing. **Proposed grade:** A, cut to B by the attack.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Users | 2025/26: **708,830** studying wholly overseas for UK qualifications (up 6%), against **658,815** international students in the UK (down 26,755). A year earlier the order was reversed: 669,950 against 685,565. **Not the first time:** in 2017/18 it was 693,695 against 458,490, until one university stopped counting 256,450 accountancy students ([HESA notes](https://hesa.ac.uk/node/138165)) | [HESA](https://www.hesa.ac.uk/news/15-12-2026/official-student-data-27000-fewer-international-students), 15 Dec 2026, `search` |
| Money | English universities' net income from this was about £0.6bn in 2024-25, up 13.8%, with 19.6% more forecast | [Office for Students](https://www.officeforstudents.org.uk/media/taolybdu/ofs-2026_21.pdf), 2026, `search` |
| Buildings | 386 branch campuses worldwide in April 2026, up from 333 in early 2023. **Uzbekistan** is reported as the third-largest host, with 17; its own officials count 30 to 32 foreign institutions. Campuses held only about 6.6% of UK overseas students in 2023/24 | [C-BERT update](https://ihe.bc.edu/pub/ljaauqrf/release/1), 2026, `search` |
| Policy | Uzbekistan repays part of the cost for branches of top-300 universities and funds 1,500 places a year. India's regulator has cleared about 15 to 22 foreign campuses (counts conflict) | [TAFS](https://tafs.uz/en/2026/12/31/branches-of-top-300-universities-in-uzbekistan-will-receive-state-support-and-1-500-annual-quotas), 31 Dec 2026; [GlobalCampus](https://glocampus.in/universities); `search` |
| Papers | "Transnational education" or "branch campus": 1.5 per 100,000 articles in 2024, 2.4 in 2026 (incomplete year) | OpenAlex, `data` |

**Compared with what.** In headcount it is now larger. In money it is tiny: one newsletter, using the universities' own returns, puts it at [£1,230 a head against £18,100](https://theadmit.uk/p/issue-023) for a foreign student in the UK.
**Who disagrees.** The first numbers from India are weak. Seven campuses had a median first class of 120. Deakin took 43 students in 2024 and 48 in 2026. Bristol aimed for 250 in Mumbai and got under half ([Top University Forum](https://topuniversityforum.in/news/foreign-universities-india-enrolment-targets-nov-2026/), `search`). [Sri Lanka](https://thepienews.com/sri-lanka-plans-tighter-oversight-of-transnational-education/), the second-largest host, plans tighter control. About 75 branch campuses have closed over the years.
**Best rival explanation.** Visa limits cut the number coming in, so the lines crossed partly because one fell. True for the crossing, but the overseas count had already grown 37% from 2020/21 to 2024/25. Much of it is partner colleges and distance learning, not campuses. Universities UK's wider count (699,660) already showed the crossing a year earlier.
**Test.** HESA's 2026/27 figures (expected between December 2027 and early 2028) show overseas students ahead of onshore ones by at least 75,000. The gap is now 50,015. Settle on the first release of both totals; void if HESA says the series cannot be compared, because 2026/27 uses an expanded record. **Now 85%** (was 80%). Basis: the overseas count has risen every year found, and the regulator reports a 15% fall in international recruitment.
**Watch next.** Second-year intakes in India; whether income per head rises; Uzbekistan's branch enrolment (not found).

---

## F4. Ticket resale price caps are spreading, but most US states still refuse
**Claim.** Laws that stop people reselling event tickets far above the first price have reached Ontario, Washington DC and the UK government's plans, while about 13 US state proposals failed in one cycle. **Stage:** early. **Proposed grade:** B.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Policy, in force | Ontario capped resale at the original total price from 25 April 2026 | [StubHub notice](https://newsroom.stubhub.com/2026/05/01/new-ontario-ticket-resale-law-what-buyers-and-sellers-need-to-know/), `search` |
| Enforcement | StubHub Canada was fined C$20,000 on 9 September 2026, and is appealing. SeatGeek was fined C$47,500 in total | [CP24](https://www.cp24.com/local/toronto/2026/09/21/stubhub-canada-fined-20k-under-ontario-law-capping-tickets-at-face-value/), 21 Sept 2026, `search` |
| Policy, starting today | Washington DC caps resale at 110%. A federal judge refused to pause the law in December | [Billboard](https://www.billboard.com/pro/dc-ticket-resale-price-cap-lawsuits-judge-denies-injunction/), Dec 2026, `search` |
| Policy, states | Vermont: 110% at small venues from 1 July 2026. Massachusetts: proposed. **Against:** California's 10% cap [died in committee on 13 August 2026](https://www.musicbusinessworldwide.com/californias-10-ticket-resale-price-cap-dies-in-senate-committee-as-stubhubs-state-lobbying-spend-hits-3-4m-this-year/) | [Hypebot](https://www.hypebot.com/ca-nc-dc-vt-me-laws-limit-ticket-resale-as-feds-fail-to-act/); [state law guide](https://tixsight.com/hub/ticket-resale-laws); `search` |
| Policy, UK | A government bill capping resale at the original price plus fees entered the Lords on 15 December 2026. Second reading is listed for 12 January 2027 | [Bill listing](https://uklawreference.com/bills/4346-resale-of-tickets-bill-hl), `search` |
| Sales (against) | StubHub still grew: $2.62bn of tickets sold in Q3 2026, up 7%, and it raised its full-year forecast | [Results release](https://www.quantisnow.com/insight/stubhub-announces-third-quarter-2026-results-6784207), `search` |

**Compared with what.** An analyst estimate repeated by [one newsletter](https://eaapartners.substack.com/p/stubhub-holdings) says capped places hold about 14% of the US and Canadian population, which looks too high. Most of the US has no cap.
**Who disagrees.** Resale sites and brokers, who are suing DC, say sellers move to unregulated channels and fraud rises. No independent before-and-after study was found on either side. Caps do not limit what the first seller charges.
**Best rival explanation.** Old idea, new press. Ireland has banned resale above face value since 2021, and Victoria in Australia has long had a 10% cap. What is new is scale, plus a US court letting one start.
**Test.** The UK Resale of Tickets Bill becomes law (Royal Assent) by 31 December 2027. **86%.** Basis: a government bill with a full year left. Judgement, no base rate looked up. A start date for the cap itself is less certain.
**Watch next.** DC appeal; first prices under the DC cap; Massachusetts.

---

## F5. India is paying for phone soap operas, mostly by automatic debit
**Claim.** Micro-dramas (one- to two-minute vertical episodes) have found their largest paying market in Asia outside China, run by Indian firms and paid through India's own payment system. **Stage:** climbing. **Proposed grade:** B.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Sales | India made $322m in 2026, more than triple 2025, passing Japan and Korea | [IBEF, citing Media Partners Asia](https://www.ibef.org/news/india-s-micro-drama-market-triples-to-us-322-million-becomes-asia-s-largest-outside-china), Nov 2026, `search` |
| Company accounts | Kuku, the largest firm, earned 1,484 crore rupees (about $175m) in the year to March 2026, up from 241.5, with a small profit after about 1,105 crore of marketing. Includes audio | [Entrackr](https://entrackr.com/fintrackr/kuku-clocks-rs-1484-cr-revenue-and-rs-89-cr-pbt-in-fy26-splurges-rs-1100-cr-on-marketing-12613298), 2026, `search` |
| Sales, second estimate | Redseer: about $270m in the year to March 2026. Its late-2025 yearly rate was already about $260m, a hint that growth has slowed | [Business Standard](https://www.business-standard.com/industry/news/india-microdrama-market-studios-platforms-monetisation-126082100595_1.html), Aug 2026, `search` |
| Users | About 40 million Indians have paid at least once; 15-17 million pay in a normal month (Redseer) | [Indian Television](https://indiantelevision.com/specials/microdramas-2026-slap-swipe-subscribe-scram/), 2026, `search` |
| Payment | 70-80% of subscribers are on automatic debit, often after a 1-rupee trial. Up to 60% would probably leave without it (FICCI-EY) | same article, `search` |
| Funding and entry | Kuku raised $85m in October 2025. JioStar entered with Tadka in April 2026 | [TechCrunch](https://techcrunch.com/2025/10/15/indias-kuku-snags-85m-as-mobile-content-wars-intensify/?sidebar=a); [Advanced Television](https://www.advanced-television.com/2026/11/26/report-micro-drama-revenue-at-20bn-in-2026/); `search` |

**Compared with what.** World revenue was about $20bn in 2026 (Media Partners Asia), so India is under 2%. Omdia says $14bn for the world.
**Who disagrees.** Redseer's own figures: half of subscribers are gone by month three and three quarters by month six. In a Meta-Ormax survey only 28% of viewers had ever paid. One investor-backed app, Dashverse's, was reportedly closing.
**Best rival explanation.** People forget to cancel. The automatic-debit figure makes this a serious one, and the central bank has asked the payments body to review [disputed debits](https://askfuzz.ai/discover/news/financial-technology-and-payment-systems/rbi-asks-npci-to-review-upi-autopay-amid-user-complaints). Micro-dramas in general are already widely covered; India's paying market is the less noticed part.
**Test.** Media Partners Asia's next yearly report (about November 2027) puts India's 2027 revenue at $480m or more, a 50% rise. Void if no comparable figure is published. **Now 45%** (was 50%). Basis: judgement. Fast growth pulls up; cancellations and a possible debit rule pull down.
**Watch next.** Any rule on 1-rupee trials; stock market filings, which would show real refund and marketing costs.

---

## F6. Games with no install take a fifth of China's market, and are being tried abroad
**Claim.** Mini games that open inside a chat or video app are growing far faster than the rest of China's games market, and a new round of instant-play attempts abroad began in 2026. The Chinese part is not early. **Stage:** climbing in China, seed elsewhere. **Proposed grade:** C.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Sales | 72.0bn yuan in 2026, up 34.5%, of which 32% is advertising. The whole market was 371.4bn, up 5.9%. Growth was over 90% in 2024, so it is steady now, not speeding up | China industry report, Dec 2026, via [Inven Global](https://www.invenglobal.com/articles/30227/chinas-gaming-market-hits-record-37142bn-yuan-in-2026-as-overseas-revenue-climbs-to-2372bn) and [app2top](https://app2top.com/news/in-2026-the-chinese-gaming-market-set-a-new-financial-record-analysis-300596.html), `search` |
| Terms | Apple cut its fee to 15% for mini apps in November 2025 | [The Register](https://www.theregister.com/2025/11/15/apple_tencent_app_deal/), `search` |
| Export | Korea's ONE Store opened an instant-play service with Tencent on 20 July 2026. No user numbers found | [Seoul Economic Daily](https://en.sedaily.com/technology/2026/07/20/one-store-launches-instant-play-game-raising-gladiator-on), `search` |
| Export | TikTok began selling an ad product made for mini games (May 2026) | [TikTok](https://ads.tiktok.com/business/en-US/blog/tiktok-growth-max-mini-games), `search` |

**Compared with what.** 72.0 of 371.4 is 19.4%, up from about 15% in 2025 (53.5 of roughly 351, my sum). Categories overlap, so this is approximate.
**Who disagrees.** Google shut its own instant-app feature in December 2025, citing [low use](https://nairametrics.com/2025/06/13/google-to-shut-down-android-instant-apps-by-december-2025-due-to-low-usage/). Telegram's mini app audience reportedly fell sharply after 2024.
**Earlier export.** 17 exported mini games earned over $472.8m outside China in the first half of 2024, but as ordinary app downloads, and one game made $378m of it ([Baijing](https://www.baijing.cn/article/49506), `search`).
**Best rival explanation.** It works only where one app holds chat, payment and identity, as WeChat does. That would keep it Chinese. Nothing found rules this out, hence C.
**Test.** The 2027 China industry report (due December 2027) puts mini games at 22% or more of the market. This does not test the export claim. **Now 78%** (was 70%). Basis: the share rose about four points in 2026; 22% needs roughly 19% growth if the market grows 5%.
**Watch next.** Any outside-China revenue figure; paid items in YouTube's Playables.

---

## Looked at and rejected
- **CD comeback:** fading. US CD revenue rose 58.6% in the first half of 2026 ([RIAA](https://www.riaa.com/wp-content/uploads/2026/08/2026-Mid-Year-Music-Industry-Revenue-Report.pdf)), but Luminate's units were up only about 3% by 10 December after 16% at mid-year, and [holiday sales fell 2%](https://ppc.land/us-holiday-vinyl-sales-climb-9-6-while-cds-slip-luminate-data-shows/).
- **4K film discs:** up 6.4% in nine months while all discs fell 6.4%. A collector niche.
- **Godot game engine:** real ([1,229 Steam releases in 2025](https://godotengine.org/article/godot-growth-stats-2026/), 375 in 2023) but widely covered.
- **Web shops outside app stores:** about 15% of mobile game spending; old news since 2025, and the numbers come from web shop sellers.
- **Under-16 social media bans:** front-page news. F2 covers the less noticed part.
- **Blue books and oral exams on campus:** widely covered since 2025; no share of courses found.
- **AI music licences:** heavily covered; key German ruling not final.
- **Human-made labels:** about 6,500 books by October 2026. Tiny.
- **Game preservation law:** the EU declined to legislate in June 2026; California's bill reportedly failed in committee.
- **Creator-owned cinema:** one big hit (Iron Lung, about $51m). One film is not a trend.
- **Three-year US degrees:** about 119 programmes, no enrolment figures found.
- **Nollywood on YouTube:** money figures are 2024 estimates; no film count found.
- **Regional-language film:** mixed. Marathi up, Tamil and Indonesian down.
- **Streaming investment quotas:** only Australia's start could be confirmed.
- **Danish book tax cut:** not law as of September 2026.
- **Japanese language tests:** no 2026 count found.
- **Tabletop games, news publishing, regional-language games:** not searched properly. A gap, not a verdict.

## Limits
Open the regulator and HESA pages before relying on them. OpenAlex coverage changes yearly and new GitHub projects rose 69% in 2026, so small rises mean little. F2 and F4 lean on US and UK law, F3 on one country's statistics.
