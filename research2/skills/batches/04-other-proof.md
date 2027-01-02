# Batch 4: Public proof other than contests

Written 2027-01-01. Labels [F]/[E]/[G] and marks `full`/`abstract`/`search` follow `METHOD.md`. Levels: **L1** someone claims it helps. **L2** a named employer or school says it uses it. **L3** a named person was hired or admitted, and they or the hirer say the work was the reason. **L4** a study with a comparison group.

This extends Parts A2-A5 and B of `research/batches/08-proof-of-skill.md`. Corrections to that file are in section 5.

## Short version

1. **Contributing to open source does not by itself go with higher pay.** German data on about 7,000 IT staff show no wage premium, although about 70% of contributors believe there is one. At Apache, people who *rose in rank* earned up to 18% more, but able people may do both. [F]
2. **Most cases found are people hired by the project they worked on, or admitted by people who could read the result themselves [G].** That may be because such firms publish these stories. Experiments in Batch 8 show that results checked by a third party also help with employers who do not know you.
3. **For PhD entry, physics staff who were asked rate letters highly, and students overrate publications compared with staff.** No study found here compares letters with papers directly. At one biomedical programme, letter ratings tracked the later output of people *already admitted*; grades, test scores and amount of earlier research did not. [F]
4. **Entry programmes are now lotteries with good odds of learning and poor odds of entry.** Google Summer of Code 2026 took 1,141 of about 15,245 applicants, 7.5%. [F]
5. **AI has damaged the cheapest proof most.** Under 1% of pull requests (proposed code changes) that maintainers flagged as AI "slop" were merged. Merge rates for one-time contributors fell 18% against the expected trend. Mentors now look at months of history, not one submission. [F]
6. **Most projects have not shut the door.** About 78-83% of written AI policies allow AI help, usually with disclosure. Closures are real but a minority. [F]
7. **Nobody has run the key test.** I again found no study that sends matched CVs with and without a GitHub link, blog, chip or paper. Claims of "3x more callbacks" had no traceable source.

## 1. What the comparison studies (L4) show

| Question | Finding | Limits | Source |
|---|---|---|---|
| Does volunteer open source raise pay? | **No premium found**; about 70% of contributors think it helps | Observational; Germany; older data | [Applied Economics 2016](https://doi.org/10.1080/00036846.2016.1218427) `abstract`. The ~7,000 figure is from a 2010 paper, "Returns to Open Source Software Engagement", with the same result (OpenAlex record, no DOI) `abstract` |
| Does *rank* in a project raise pay? | Apache rank linked to up to 18% higher wages (an early version said 13-27%) | Able people may both rise and earn more | [Hann et al. 2013](https://doi.org/10.1287/isre.2013.0474) `abstract` |
| Do developers *act* as if it helps? | Job movers were about 16% more active while searching than people who moved for other reasons (22,900 developers) | Shows belief, not benefit | [Labour Economics 2025](https://doi.org/10.1016/j.labeco.2025.102800), figure via [ifo](https://ifo.de/publikationen/2024/working-paper/career-concerns-public-good-role-signaling-open-source-software-0) `search` |
| Does a visible activity record move people? | After GitHub let users show private work in 2016, more active users moved to large firms about 5-5.7% more often | Mostly *employer* code, not hobby projects. Working paper | [NBER conference paper](https://conference.nber.org/conf_papers/f210039/f210039.pdf) `search` |
| Stack Overflow and jobs | After a new job, reputation-earning activity fell 23.7%, other activity 7.4% | Shows motive, not that employers cared | [Management Science](https://doi.org/10.1287/mnsc.2018.3264) `abstract` |
| Do mentoring programmes create lasting contributors? | Event entrants became core developers more often than matched others: 12.1% against 9.6%. Mentored entrants (739 from Summer of Code, 170 from LFX) became core more often than other event entrants (14.0% against 10.6%) but left sooner (median 5.9 months against 9.8) | Says nothing about jobs. Only counts people with 3+ commits | [arXiv 2604.22120](https://arxiv.org/abs/2604.22120) `full` |
| Undergraduate research and graduate entry | Matched students with 10+ hours a week over two or more terms were more likely to enter graduate training. **Just having "done research" was not enough** | Matching cannot remove ambition | [BioScience 2018](https://doi.org/10.1093/biosci/bix163) `abstract` |
| Patents and pay | Patent grant: about 3% of a year's pay, temporary. Highly cited patent: 30% three years later | Finland, mostly employees; 2012 | [Returns to Inventors](https://doi.org/10.1162/rest_a_00269) `abstract` |
| Licences and pay | Licensed workers earn 6-19% more than similar unlicensed workers across 44 countries | Partly because entry is limited | [NBER w35424, 2026](https://doi.org/10.3386/w35424) `abstract` |
| Referrals | Referred applicants are more likely to be hired though their skills look similar | Nine large firms, 2015 | [QJE](https://doi.org/10.1093/qje/qjv010) `abstract` |
| Contacts | In experiments on over 20 million LinkedIn users, moderately weak ties led to the most job moves | One platform | [Science 2022](https://doi.org/10.1126/science.abl4476) `abstract` |

**Skills-based hiring is mostly talk.** Firms dropped degree requirements about four times as often in 2023 as in 2014. That changed fewer than 1 in 700 hires, about 97,000 of 77 million. 45% of firms changed the advert and little else ([Burning Glass and Harvard, Feb 2024](https://www.burningglassinstitute.org/research/skills-based-hiring-2024)) [F, `search`]. In the National Association of Colleges and Employers' autumn 2025 survey, 70% of employers *said* they hire on skills ([NACE](https://naceweb.org/job-market/trends-and-predictions/employer-use-of-skills-based-hiring-practices-grows), 183 respondents, `search`). The first number measures hires; the second measures statements.

**Cold applications.** One vendor reports that about 40% of referred applicants reach an interview, against about 3% of inbound ones ([Ashby](https://www.ashbyhq.com/talent-trends-report/reports/referrals), 2021-2025) [E, `search`]. Referred people are pre-selected, so this is not the gain from getting a referral.

## 2. What the people who decide say they look at

| Who | What they say | Source |
|---|---|---|
| US physics PhD directors, nearly all programmes | Letters and physics/maths grades rated highest | [Potvin et al. 2017](https://link.aps.org/doi/10.1103/PhysRevPhysEducRes.13.020142) `search` |
| Physics faculty compared with applicants | Applicants think statements, research and **publications** matter more than faculty do | [Chari & Potvin 2019](https://doi.org/10.1103/physrevphyseducres.15.023101) `abstract` |
| One physics department's scoring sheet, 321 applicants | Research 25%, academic preparation 25%, personal qualities 25%, fit 15%, tests 10% | [arXiv 2110.04329](https://arxiv.org/abs/2110.04329) `full` |
| Biomedical PhD intake, North Carolina, 2008-2010 | Letter ratings tracked first-author papers. Grades, scores, months of research and interviews did not. Covers admitted students only | [PLOS ONE 2017](https://doi.org/10.1371/journal.pone.0169121) `full` |
| Economics admissions coordinators | Grades in maths and economics, letters, and the quantitative test | [Boileau 2020](https://informahealthcare.com/doi/full/10.1080/00220485.2020.1731385) `search`; sample size not seen |
| Johns Hopkins computer science, official page | Accepts many without publications and rejects some with several | [FAQ](https://www.cs.jhu.edu/academic-programs/graduate-studies/phd-program/phd-admissions-faqs) `search` |
| 200+ engineering leaders, 2025 | Side projects 38%, internships 35%, public code 34%, degree 23%, credential programmes 4% | [CodePath via Fortune](https://fortune.com/2025/12/18/tech-hiring-slow-but-not-fully-stalled-exclusive-codepath-data-new-secret-to-land-tech-role/) `search`. CodePath trains students, so it has an interest |

I found no large survey showing that hiring managers *stopped* reading portfolios. That claim stays at L1. Timing matters too: 55 US research universities made about 15% fewer doctoral admissions for autumn 2026 ([AAU](https://www.aau.edu/newsroom/new-phd-admissions-data-show-threat-us-STEM-workforce)) [F, `search`]. At one large university, 15.0% of 171,347 doctoral applications succeeded in 2013-2023 ([arXiv 2603.22805](https://arxiv.org/abs/2603.22805)) [F, `full`].

## 3. Route by route

### Open source
- **Odds.** Summer of Code 2026: 15,245 applicants, 23,371 proposals ([Google](https://opensource.googleblog.com/2026/04/the-journey-begins-meet-the-2026-gsoc-contributors.html)), 1,141 accepted ([FAQ page](https://developers.google.com/open-source/gsoc/faq)) [F, `search`]. By organisation: Rust 13 of 96 proposals ([Rust](https://blog.rust-lang.org/2026/04/30/gsoc-2026-selected-projects/)); stdlib 5 places for 75 ([stdlib](https://dev.to/stdlib/gsoc-2026-selected-projects-3d7d)). LFX: 120 applications for 7 projects at Microcks in 2025 ([CNCF](https://www.cncf.io/blog/2025/07/30/microcks-feedback-for-mentorship-applicants/)). Outreachy shrank from 21 interns (December 2025) to 13 (May 2026) for lack of money ([alumni page](https://www.outreachy.org/alums/)).
- **After entry.** 47% of 100 LFX graduates from 2020-2021 said it helped them get a job ([Linux Foundation](https://project.linuxfoundation.org/hubfs/LF%20Research/LFX%20Mentorship%20in%20Open%20Source%20-%20Report.pdf)) [E, `search`; the organiser's own survey].
- **Noticed (L3).** Zed, a code editor company, has published two articles on staff [hired through GitHub](https://zed.dev/blog/hired-through-github-part-1). Junkui Zhang's Windows work led to a job. Bennet Fenner found Zed in 2023, interned in March 2024 and joined in April ([part 2](https://zed.dev/blog/hired-through-github-part-2)). GitLab hired contributors Greg Myers and Rajendra Kadam ([GitLab, 2021](https://about.gitlab.com/blog/you-are-hired-two-gitlab-contributors-turn-their-success-into-full-time-engineering-roles/)). Anish Kumar Sarangi was a 2018 Summer of Code student and joined the Internet Archive in May 2020 ([Archive](https://blog.archive.org/2022/03/08/google-summer-of-code-is-a-win-win-for-contributing-students-and-mentoring-organizations-thank-you-google/)). All `search`.
- **Noticed through an own project (L3, very rare).** Peter Steinberger joined OpenAI after OpenClaw ([The Register, Feb 2026](https://www.theregister.com/2026/02/16/open_ai_grabs_openclaw)). Georgi Gerganov's llama.cpp team joined Hugging Face ([Feb 2026](https://simonwillison.net/2026/Feb/20/ggmlai-joins-hugging-face/)). Anthropic bought Bun, which had no revenue ([Bun, Dec 2025](https://bun.sh/blog/bun-joins-anthropic)). `search`.
- **Mixed.** Anthony Eid applied to Zed a few times before a staff member approached him on Discord. The repository helped, but a person opened the door.
- **Backfired.** Denis Pushkarev left a well-paid job to maintain core-js, code used by much of the web. He reported about $400 for a month with about 250 hours of work, plus abuse from users ([his account, 2023](https://github.com/zloirock/core-js/blob/master/docs/2023-02-14-so-whats-next.md)) [F, `full`, self-reported]. Kubernetes retired Ingress NGINX, which one or two people maintained in spare time ([Kubernetes](https://www.kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)) `search`. 60% of maintainers call themselves unpaid hobbyists ([Tidelift 2024, 400+ replies](https://www.theregister.com/2024/09/18/open_source_maintainers_underpaid/)) `search`. Of 1,932 *popular* projects, 16% were abandoned; 41% of those were rescued ([2019 study](https://doi.org/10.1109/esem.2019.8870181)) `abstract`.

### Research
- **Odds.** NeurIPS, a top machine-learning conference, had 30,709 valid main-track papers in 2026, up from 21,575 ([NeurIPS](https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-main-track-review-process/)); the 2025 rate was 24.5%. ICLR 2026 accepted 27.4% ([ICLR](https://blog.iclr.cc/2026/03/31/a-retrospective-on-the)). `search`. I found no clean study linking such a paper to a job.
- **Noticed (L3).** Hannah Cairo, 17, disproved a 40-year-old conjecture, posted it in February 2025 and began a PhD at Maryland that autumn without a degree ([UMD](https://cmns.umd.edu/news-events/news/teen-solved-40-year-old-math-mystery-now-shes-seeking-phd-umd)). She had earlier emailed a Berkeley professor to join a graduate class. Even so, only Maryland and Johns Hopkins were reported willing to admit her ([Yahoo, citing Quanta](https://www.yahoo.com/news/articles/mathematicians-startled-17-old-uncanny-200520635.html)). `search`.
- **A route for the rejected (one programme, no control group).** A one-year research training programme took 45 people, 18 of whom had been refused by graduate schools. 17 of those 18 then entered PhD programmes ([CBE-LSE 2016](https://doi.org/10.1187/cbe.16-01-0054)) [F, `full`]. The programme selected its members.
- **Residencies.** Anthropic says over 40% of its first fellows later joined full time ([Anthropic](https://alignment.anthropic.com/2025/anthropic-fellows-program-2026)). MATS, an AI-safety programme, says about 80% of pre-2025 alumni still work in that field ([MATS](https://matsprogram.org/apply)). Both are self-reported, and neither gave an applicant count I could find. (The AI writing this was made by Anthropic.)
- **No effect.** In 2024 an applicant with several first-author papers at top venues reported being refused by PhD programmes ([Reddit thread](https://lr.us.psf.lt/r/MachineLearning/comments/1c2pnam/d_multiple_firstauthor_papers_in_top_ml/kzmqbks/?context=3)) [E, `search`, anonymous].
- **Backfired.** MIT said in May 2025 that it had no confidence in the data of a much-praised preprint by a doctoral student ([TechCrunch](https://techcrunch.com/2025/05/17/mit-disavows-doctoral-students-paper-on-ai-productivity-benefits)). A mentoring firm for high-schoolers drew criticism after one person was listed on 113 AI papers in a year ([news report](https://aitopics.org/doc/news:56E29FC2)). One count found 10,409 retracted paper-mill articles up to 2024 ([Scientometrics 2026](https://doi.org/10.1007/s11192-026-05751-6)) `abstract`. ProPublica found a market selling publication to school pupils; an Ivy League admissions officer called it a "fast-growing epidemic" ([2023](https://www.propublica.org/article/college-high-school-research-peer-review-publications)) `search`.

### Hardware built and measured
- **Noticed (L1: nobody says the chip was the reason).** Sam Zeloof made a working chip in a garage in 2018. Atomic Semi, his company with chip designer Jim Keller, was founded in October 2022 ([Wikipedia](https://en.wikipedia.org/wiki/Sam_Zeloof)) and later raised $500m as Fab2 ([citybiz](https://www.citybiz.co/article/906156/fab2-raises-500m-to-build-compact-chipmaking-facilities/)) `search`.
- **Ordinary cases: not found.** Two searches for anyone hired because of a Tiny Tapeout chip or a home-built board returned nothing. One recent run had 237 designs ([Tiny Tapeout](https://tinytapeout.com/press/)) `search`. So the chip is a fair *exercise*, and its job value is **unproven**.
- **Failures.** Efabless, which made Tiny Tapeout's chips, shut down in early 2025 with two runs unfinished ([Tom's Hardware](https://tomshardware.com/tech-industry/semiconductors/efabless-shuts-down-fate-of-tiny-tapeout-chip-production-projects-unclear)). The Hackaday Prize ended in 2023; its replacements offer $150 vouchers ([Hackaday](https://hackaday.com/2023/11/07/hackaday-prize-2023-ending-10-years-on-a-high-note)). `search`.

### Writing and video
- **Live check, 2 January 2027 [F].** On Hacker News, "look what I made" posts rose from 950 in November 2022 to 4,456 in November 2026. Posts with 100 or more points went only from 61 to 75. The chance for one post fell from 6.4% to 1.7% (`tests/LIVE-CHECKS.md`).
- **Noticed.** Keller Jordan published the Muon training method in late 2024 as a speed record and a blog post, not a paper, and joined OpenAI that December. He is reported as saying Muon helped him get in ([36Kr](https://www.36kr.com/p/3338821439222025)) `search`. He already had a public record of fast-training work. Chris Olah, with no degree, got a Google Brain internship after independent research and a widely read blog ([80,000 Hours](https://80000hours.org/podcast/episodes/chris-olah-unconventional-career-path/)) `search`; the blog's exact role is second-hand.
- **Not noticed.** A former hiring manager calls developer blogs mostly overrated ([Boot.dev](https://blog.boot.dev/jobs/do-you-need-to-blog)). One forum writer said their site "never got me anything" ([thread](https://news.ycombinator.com/item?id=41656015)). `search`.
- **Video.** I could not confirm anyone hired *because of* technical videos. Grant Sanderson worked at Khan Academy in 2015-16, but the sources credit a talent search, not his channel. No study was found for blogs or videos.

### Stack Overflow, patents, certificates
- **Stack Overflow is finished as new proof.** 757 new questions were asked in November 2026 ([API count](https://fourweekmba.com/ai-stack-overflow-questions-fell-99-3-since-chatgpt-to-757/)), against 207,000 in March 2014 ([DataHub](https://datahub.io/blog/stack-overflow-collapse)) [F, `search`].
- **Patents are easily faked as a signal.** Eight firms were likely selling UK *design registrations*, which nobody checks for novelty, to Indian academics as if they were patents ([2025 study](https://doi.org/10.1007/s40979-025-00185-8)) `abstract`. A US proxy suggests about 12% of individual inventors' patents were sold to large firms ([MPRA](https://mpra.ub.uni-muenchen.de/58838/1/MPRA_paper_58838.pdf)) [E, `search`].
- **Licences work where law requires them.** Voluntary certificates are weak: 4% in the CodePath survey, and small gains in Batch 8.

### Freelancing, products, grants, cold outreach
- **Freelancing.** A first public rating helps (Batch 8, Pallais). Getting it is harder now: demand for writing and translation work fell 20-50% against trend after ChatGPT, while machine-learning work grew 24% ([2025 study](https://doi.org/10.1016/j.jebo.2024.106845)) [F, `abstract`]. I found no sound figure for people who never get a first job.
- **Products.** 17% of new subscription apps reached $1,000 a month in 2025, down from 19% ([RevenueCat](https://www.revenuecat.com/state-of-subscription-apps-2026/)) [E, `search`; vendor, customers only]. Paying customers are strong proof because strangers spent money, but I found no hiring study.
- **Grants.**

| Grant | Odds | Notes |
|---|---|---|
| NLnet (open internet, software, hardware) | 1,215 of almost 8,500, **about 14%** | Best documented. Paused in summer 2026, reopened in September ([June](https://nlnet.nl/news/2026/20260612-NGIZero-stocktaking.html), [August](https://nlnet.nl/news/2026/20260808-60-new-projects.html)) `search` |
| Emergent Ventures | Not published | A 2022 remark that about 10% reach an *interview* ([guide](https://hub.causo.ai/guides/emergent-ventures-acceptance-rate)) `search` |
| Thiel Fellowship | Not published; 12 people in 2026 | $250,000 each. One fellow's firm, Sense, closed in 2017 ([Fortune](https://fortune.com/2017/06/12/hello-sleep-tracking-shut-down)). Reports of fellows returning to college range from 7% to about 25% `search` |
| 1517 Medici | Not published | From $1,000; **North America only** ([1517](https://1517fund.com/medici)) `search` |
| Z Fellows | Not published | $10,000, one week `search` |

  I found no study comparing winners with near-winners for these. The core-js author says he applied for "a lot" of grants and every application was ignored.
- **Cold outreach.** An experiment sent near-identical emails to about 6,500 US professors. White men got access 26% more often than women and minorities when asking for a meeting a week ahead ([2012](https://business.columbia.edu/faculty/research/temporal-distance-and-discrimination-audit-study-academia)) [F, `search`]. So a reply reflects more than the work. No experiment tested sending *finished work*. I could not confirm a clear 2025-26 case of someone hired that way; **unproven**, but cheap to try.

## 4. What AI changed in 2025-2026

| Area | Measured change | Source |
|---|---|---|
| Flagged "slop" code | 1,786 pull requests in 76 projects. Under 1% merged, about 98% closed. Two projects supplied 42% | [arXiv 2611.15159](https://arxiv.org/abs/2611.15159) `full` |
| One-time contributors | Merge rate 18.18% below the expected level, 294 projects | [arXiv 2607.04003](https://arxiv.org/abs/2607.04003) `full` |
| Inexperienced AI users | 31% lower acceptance and 4.5 times more review comments than experienced AI users | [2026 study](https://doi.org/10.1145/3793302.3793597) `abstract` |
| Closed doors | tldraw began closing outside pull requests in January 2026 ([tldraw](https://tldraw.dev/blog/stay-away-from-my-trash)); GitHub lets projects switch them off | `search` |
| **Counter-evidence** | 118 of 1,000 popular projects had an AI policy; 78% of those allow AI. After adopting one, 102 projects saw no lasting change | [2605.16706](https://arxiv.org/abs/2605.16706), [2612.25469](https://arxiv.org/abs/2612.25469) `abstract` |
| Summer of Code | One mentoring organisation withdrew because of the load. Some mentors now choose by months of earlier work and live interviews. The 2027 slides cap proposals at two; an FAQ still says three | [arXiv 2610.38167](https://arxiv.org/abs/2610.38167) `full`; [slides](https://developers.google.com/open-source/gsoc/resources/downloads/GSoC2027Presentation.pdf) `search` |
| Fake stars | About 6 million suspected. Bought stars are followed by a small lift for under two months, then by *fewer* real ones | [arXiv 2412.13459](https://arxiv.org/abs/2412.13459) `full` |
| arXiv | Since October 2025, computer-science reviews and position papers need prior peer review. Since May 2026, unchecked AI text can mean a one-year ban | [404 Media](https://404media.co/arxiv-changes-rules-after-getting-spammed-with-ai-generated-research-papers), [TechCrunch](https://techcrunch.com/2026/05/16/research-repository-arxiv-will-ban-authors-for-a-year-if-they-let-ai-do-all-the-work) `search` |
| Conferences | A detector scored 273 of 969 NeurIPS position papers as fully AI-written. ICLR rejected papers with confirmed invented references | [NeurIPS](https://blog.neurips.cc/2026/06/02/ai-generated-papers-in-the-neurips-2026-position-paper-track/), ICLR above `search`. Detectors make mistakes |

## 5. Corrections to the earlier file
- Batch 8 listed an unclear "5.7% job outcome" as support for open source. It is about moves to *large employers*, driven by visible **work** code. It does not support hobby projects.
- It gave only positive observational evidence on open source and pay. The German null result belongs beside it.
- Its arXiv entry covered endorsement only. The two rules above are further limits on unaffiliated people.

## 6. How long it takes
Documented successes only, so this is a **best case**:

| Person | From | To | Time |
|---|---|---|---|
| Keller Jordan | Muon, October 2024 | Job, December 2024 | Under 2 months after Muon, but after an unknown longer period of earlier public work |
| Hannah Cairo | Preprint, February 2025 | PhD, autumn 2025 | About 6 months, after graduate classes |
| Bennet Fenner | Found Zed, 2023 | Job, April 2024 | 4-15 months |
| Anish Kumar Sarangi | Summer of Code 2018 | Job, May 2020 | About 2 years |
| Sam Zeloof | First chip, 2018 | Company, October 2022 | About 4 years |

Plan for one to two years of steady work, not one launch [G]. The undergraduate study points the same way: two terms at 10+ hours a week. A 20-hour project is a test of interest, not proof.

## 7. Verdicts

| Route | Share reaching the noticed level | Typical cost | Who notices | Highest evidence | AI damage so far | Verdict |
|---|---|---|---|---|---|---|
| Repeated patches to one project | Unknown; about 10-14% of persistent newcomers become core | $0; 6-18 months [G] | Its maintainers; firms built on it | L3 for jobs; L4 mixed for pay | High for one-off patches, low for a long record | **Best open route.** Choose a project whose owner hires |
| Own open-source project | Tiny; unknown | $0; years | Users, large tech firms | L3 | Medium; stars are devalued | Long shot; upkeep is unpaid |
| Summer of Code, LFX, Outreachy | 7.5% at Summer of Code | $0; months before applying | Mentors | L4: more become core, but stays are shorter; L1 for jobs | High at selection | Good if you already contribute. 2027 applications: 15-30 March. Age 18 or over; students or open-source beginners, reportedly with under two years' experience, so check the rules |
| Long research work with a supervisor who writes a letter | Unknown | 10+ h a week, a year | Admissions committees | L4 (matched; graduate training in general, not PhD entry alone) | Low | **Best-supported route to graduate study**; not compared with other routes |
| Papers and preprints | 24-27% at top machine-learning venues | 6-18 months [G] | Labs, committees | L3 | High | Useful with a letter; weak alone; never pay to publish |
| Research residencies | Applicant numbers unpublished | Paid, full time | The host lab | L2 | Unknown | Excellent if admitted |
| Hardware built and measured | Unknown | About €370 (Batch 8); 7-9 months | Specialists | L1 | Low | Unproven but hard to fake |
| Technical blog | Unknown | $0; 1-2 years | Experts in a narrow topic | L3 | Medium [G] | Works as a *record of a result* |
| Technical video | Unknown | 60-150 h each | Viewers | L1 | Medium [G] | Unproven for hiring |
| Stack Overflow | Near zero now | - | Few | L4 on motive only | Severe | **Drop** |
| Patent | ~12% sold to large firms [E] | High, varies | Own employer | L4 | Low | Poor for individuals |
| Paid placement or apprenticeship (added after the attack) | Unknown | Paid | The host employer | L4, one US programme (LaunchCode, Batch 2); the apprenticeship part did most of the work | Unknown | **Worth seeking first**; it gives the experience that employers say is missing |
| Licence | Set by the exam | Varies | Regulated employers | L4 | Low | Good only where required |
| Voluntary certificate | High | Low | Few | L4, small gains | Medium | Supplement |
| Freelance record | Unknown | Time and low early pay | Clients | L4 (Batch 8) | High in writing and translation | Good in growing niches |
| Product with paying customers | 17% of new apps reach $1,000 a month | Months | Customers, buyers | L3 | Medium [G] | Strong and honest; most fail |
| Individual grants | ~14% at NLnet; others hidden | 10-40 h to apply [G] | Funders | L2 | Unknown | Worth trying with work in hand |
| Cold outreach with finished work | Unknown | Hours | One reader | L1 | High for generic email [G] | Cheap; send to people who can judge it |

## Gaps
- No callback experiment on portfolios, papers, chips or blogs. No applicant counts for most grants and residencies.
- Many L3 stories come from the employer. Companies publish hires, not the contributors they ignored.
- No named, on-record Summer of Code reject or failed PhD applicant was documented well enough to use; those losses are nearly invisible.
- Employer blogs and news pages could not be opened, so most cases are `search`.
- Costs marked [G] are judgement. Hardware employers outside software were barely covered.

## Candidate predictions

| # | Prediction | Chance | Settles, source | Disproved if |
|---|---|---|---|---|
| 1 | Google reports fewer than 23,371 proposals for Summer of Code 2027 | 68% [G]; leans on a cap of two that is not confirmed | 2027-06-30, Google Open Source Blog | 23,371 or more. Void if not published |
| 2 | NeurIPS 2027 reports more than 30,709 valid main-track submissions | 76% [G] | 2027-12-31, NeurIPS blog | 30,709 or fewer |
| 3 | Stack Overflow gets fewer than 400 new questions in June 2027 (replaces "fewer than 1,000", which was already true) | 60% [G] | 2027-07-31, Stack Exchange public data | 400 or more |
