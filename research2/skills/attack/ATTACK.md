# Attack on skills batches 1-5 and the two tests

Checked 2027-01-01 by an agent that did none of the original work. Labels: [F] fact, [E] my estimate, [G] my judgement. `full` = I opened the paper or data. `abstract` = abstract only. `search` = I saw a search summary only, so it is weaker.

**Overall.** Most numbers survive. The Indeed script reruns exactly. The weak points are the scoring rule in batch 1, several L-level labels, one contest named wrongly, one pooled study misread, and a YouTube test whose controls cannot catch the error that matters most.

**Severity.** **Critical** = a reader takes away something false or unsupported as a headline. **Major** = changes a verdict, a score or an action. **Minor** = wording or precision.

**Count:** 3 Critical, 15 Major, 14 Minor.

## 1. Issues

### Critical

**S1. "Claimed, not shown" mixes "checked and doubtful" with "nobody has data".** `01`, short version 1 and the score table.
- Text: "Fourteen are "Claimed, not shown"."
- Why it misleads: 11 of those 14 rows score 0 on everything. For most of them the cell says no neutral data was found. That is a fact about the data, not about the skill. GPU kernels, GNC and power electronics then share a label with penetration testing, where adverts fell 45.9%. Finding 2 admits this, but the table, which people will copy, does not.
- Evidence: I searched again for a fair GPU-kernel pay comparison and found none. Job sites give averages from $107,000 to $200,000 for the same search word ([ZipRecruiter](https://www.ziprecruiter.com/Jobs/Cuda-Engineer/2), [Salary.com](https://www.salary.com/research/salary/opening/software-accelerator-gpu-programming-salary), `search`). So the honest label is "not tested".
- Fix, finding 1: "Under our rule, 14 skills have some evidence of scarcity, 4 have evidence that points against it, and 11 **could not be tested** because no neutral data was found. Untested skills include GPU kernels, GNC and power electronics. Do not read "untested" as "not scarce"."
- Fix, table. Replace the single word "Claimed" with:
  - **Evidence against or mixed (4):** chip verification, penetration testing, regulatory affairs, biologic drug manufacturing.
  - **Not tested (8):** power electronics, transformer winding, gas-turbine service, chip-plant technicians, GPU kernels, industrial control security, GNC, explosives.
  - **One weak sign (2):** automation and controls, ship officers.
  - If "one weak sign" is kept apart, finding 1 should read "4 against or mixed, 8 not tested, 2 with one weak sign". Use these three numbers, not 4 and 11.

**S2. Point d is a free point, so "Possibly scarce" usually means one piece of evidence.** `01`, scoring rule.
- Text: "**d** at least one of a-c rests on a source that does not sell training, recruiting or lobbying for the field."
- This differs from `METHOD.md`, where d is "the source does not sell training, recruiting or lobbying for that field". The batch version can never be earned alone. It simply doubles any one point that comes from a neutral source.
- My count from the table: **12 of the 14 "Possibly scarce" rows have only one point of substance.** Only grid protection and data-centre electrical work have two. Nuclear also has two, not three. Without d, no row passes 2 out of 3.
- The rule also punishes two real signals. Grid protection (b and c) and data-centre work (a and c) get the same 2 as mining engineering, which has one.
- Fix, add under the rule: "Point d describes the source, not the skill. Counting only a, b and c, three skills have two signs of scarcity (nuclear, grid and power systems, data-centre electrical work), 14 have one, and 12 have none. **No skill has all three.**" Show the table as "signs 0-3" plus "neutral source yes/no".

**S3. The only "Scarce" verdict does not hold, and the word "only" depends on inconsistent scoring.** `01`, short version 1.
- Text: "**Only one of 29 skills reaches "Scarce" under our rule: nuclear plant work, with the minimum 3 points.**"
- Nuclear joins two jobs. The pay figure covers all nuclear utility jobs for one year: 2.7% against 1.5% ([energy department](https://www.energy.gov/ne/articles/4-workforce-trends-nuclear-energy-2026), `search`, confirmed). The supply figure counts engineering degrees. Plant operators do not need that degree, so it says nothing about them [background knowledge, not checked]. No demand number sits beside the 454 degrees. The same survey calls the 208 doctorates of 2022 the most since 1966 ([ORISE](https://orise.orau.gov/stem/reports/ne-brief-84-2022-data.pdf), `search`), which the row leaves out. The pay source is the government office that promotes nuclear power.
- Grid protection was refused d because "Both come from engineers' associations". But the German ratio is built from the federal employment agency's own job and jobseeker records, scaled up because only about a fifth of such jobs are reported ([method notes, 2016 and 2021 editions](https://www.bayika.de/bayika-wAssets/docs/aktuelles/2021/VDI-IW-Ingenieurmonitor_2021-1.Quartal.pdf), `search`). Medical physics *did* get d, though the cell itself says "The authors are physicists arguing for higher pay". Same situation, opposite score.
- With d treated evenly, grid and power-system engineering reaches 3 and nuclear drops to 2.
- Fix, finding 1: "**No skill is shown to be scarce on all counts.** The two best-supported are power-system engineering in Germany (238 open jobs per 100 unemployed, and far more retirements than graduates) and nuclear work in the US (pay up 2.7% after inflation in one year, few degrees). Both figures cover broad groups, not one job. Changing one judgement in the scoring swaps which of them comes first."

### Major

**S4. The Optiver headline names the wrong contest.** `03`, short version 4, route table, verdict table.
- Text: "| **Optiver Ready Trader Go** | 16 finalist teams in 2023; entrants not found | [Seven direct offers]".
- Evidence: the cited [trade-magazine page](https://issuu.com/aage247/docs/innovation_-_private_sector_issuu/s/10740684) (`search`) describes **Ready Trader One**, the predecessor. It compares itself with 2019, so it is from about 2020-21 [E]. It says 101 active entries reached the last public round and eight places were in the final. I did find the "seven direct offers" sentence again, so the count is now seen twice, but both times on the same page. Optiver's own page gives [8 finalist teams, 11 people](https://optiver.com/ready-trader-go-winner-announced-at-grand-final/) for one 2023 final, in Sydney. The 16 may add regions.
- Fix: "**Optiver Ready Trader One** (about 2020-21, since replaced): Optiver says it made seven direct offers from that campaign, which had 101 active entries in the last public round. No offer count was found for Ready Trader Go." In the verdict table change "Unknown; seven offers" to "Unknown; the seven offers were from the older contest".

**S5. The pooled AI-learning study is misread, and the key result is missing.** `02`, "How to study".
- Text: "a review of 23 studies found no clear effect on learning, good or bad: +0.14 of a standard deviation, range -0.18 to +0.47".
- Evidence ([arXiv 2605.04779](https://arxiv.org/abs/2605.04779), `full`): the 23 studies cover productivity *and* learning. Only **10** measure learning, with 1,069 people, all in programming, 6 of them not randomised. Results differ hugely (I² = 86%). Where students could still use AI in the exam, the gain was **+0.76**. Where they could not, it was **-0.06** (-0.36 to +0.24).
- So the +0.14 averages two different things. It is not evidence "against harm" in the sense the batch means.
- Fix: "**Neither harm nor gain shown:** a review pooled 10 programming studies with 1,069 learners. When AI was banned in the exam, AI-taught students did about the same (-0.06, range -0.36 to +0.24). When AI was allowed in the exam they scored much higher (+0.76). That shows help from the tool, not learning." Also change short version 6, "though pooled results are mixed", to "though a pooled study of 10 programming courses found no clear loss".

**S6. "The letter matters more than the paper" and "Strongest for a PhD" are not shown.** `04`, short version 3 and the verdict table.
- Text: "**For PhD entry, the letter matters more than the paper.**" marked [F].
- What the sources show: (1) US physics directors *say* they value letters, in a survey from 2013-14 ([APS talk](https://meetings-archive.aps.org/damop/2018/k08/2), `search`). (2) Students rate publications higher than faculty do ([2019](https://doi.org/10.1103/physrevphyseducres.15.023101), `abstract`). That compares two groups of people, not letters with papers. (3) The North Carolina study looked only at people **already admitted** and asked who published later ([2017](https://doi.org/10.1371/journal.pone.0169121), `abstract`). It is not about entry.
- "Strongest" rests on the 2018 BioScience study. It covers undergraduates, mainly from under-represented groups, and "a science-related graduate training program", not PhD entry ([abstract](https://doi.org/10.1093/biosci/bix163)). It did not test letters or compare research time with papers.
- Fix, finding 3: "**For PhD entry, letters are highly rated by the physics staff who were asked (2013-14), and students overrate publications compared with staff. No study found here compares letters with papers directly.** [F]" Change the verdict to "**Best-supported route to graduate study**; not compared with other routes".

**S7. Several L3 and L4 labels break `METHOD.md`.** L3 needs named people who were hired or admitted "and say the proof was the reason".

| File and row | Given | Should be | Why |
|---|---|---|---|
| `04` hardware, Sam Zeloof | "L3, one extreme case" | **L1** | No source says the chip was the reason. Batch 5 rates the same person **L1** |
| `04` Summer of Code, "L4 for staying, L3 for jobs" | L4, L3 | **L4 for becoming a core member; staying is worse; L1 for jobs** | See S8. Sarangi "joined" the Archive two years later; no reason is quoted |
| `03` Indian olympiads | "L3, the cleanest" | **L2** (the school's written rule) | No named person. In practice an L2 rule like this is *stronger* than an L3 story, so say so |
| `03` IOI, Cognition | "L2-L3" | **L1** | A start-up boasting about its team is not a hiring reason |
| `03` Kaggle | "L3, mostly old cases" | **L2**, plus L3 only if a person is quoted | "Nvidia employs 15" is a count, not a reason |
| `03` forecasting, Barrett | "L3" | **L1-L2** | A biography on an employer page. No hirer or reason quoted |
| `03` hackathons, Reworkd | "L3, rare" | **L1** | A project became a company. No reason from Y Combinator |
| `03` IMO | "L4 for talent" | **L4, and it found no detectable medal effect** | As written, a reader sees the top level for a route where the test of the *proof* came up empty |
| `05` Vsauce2 | "L2-L3" | **L2** | No quote giving the reason |

- Fix for the verdict tables: use the third column and put the finding, not just the level, in the cell.

**S8. Summer of Code is credited with longer stays; the paper found shorter ones.** `04`, verdict table and section 1.
- Text: "L4 for staying, L3 for jobs" and "Mentored entrants (739 from Summer of Code, 170 from LFX): 14.0%, but a median stay of 5.9 months".
- Evidence ([arXiv 2604.22120](https://arxiv.org/abs/2604.22120), `full`): mentored people stayed **5.9 months against 9.8** for people from unmentored events such as Hacktoberfest-type entry. They became core members more often, 14.0% against 10.6%. The batch leaves out both comparison figures.
- Fix: "Mentored entrants became core more often than other event entrants (14.0% against 10.6%) but left sooner (median 5.9 months against 9.8)." Verdict cell: "L4: more become core, but stays are shorter".

**S9. Open-source pay: the two findings do not conflict, and the 18% / 13-27% question is settled.** `04`, short version 1 and section 1; `03`, section 1.
- Text: "**The best pay evidence on volunteer open source conflicts, and the broad study finds nothing.**"
- Evidence: the published 2013 paper says "as much as an 18% increase in wages" ([abstract](https://doi.org/10.1287/isre.2013.0474)). The 13-27% comes from an earlier extended abstract ([INFORMS supplement](https://pubsonline.informs.org/doi/suppl/10.1287/mnsc.1060.0554/suppl_file/mnsc.1060.0554-sm-robertshannslaughter_7_06ec.pdf), `search`). **Use 18%.** The same team's 2002 paper also found that *contributing more* did not go with higher pay; only *rank* did ([ICIS 2002](https://aisel.aisnet.org/icis2002/33), `search`). That agrees with the German result. The two German papers use the same kind of data and overlap in result, so count them as one.
- Fix, finding 1: "**Studies agree that contributing to open source does not by itself go with higher pay.** A German study of about 7,000 IT staff found no premium. At Apache, only people who rose in rank earned more, by up to 18%, and able people may do both." In the table replace "Apache rank linked to 13-27% higher wages (early version). The 2013 paper calls rank a credible signal" with "Apache rank linked to up to 18% higher wages (2013 paper; an early version said 13-27%)". Batch 3 is correct.

**S10. "Proof works best when the person who checks it is the person who decides" may be created by who publishes stories.** `04`, short version 2; also rule 2 at the end of `03`.
- Text: "Nearly every clear case here is someone hired by the project they worked on, or admitted by people who could read the result themselves."
- Most cases come from company blogs: Zed, GitLab, Internet Archive, Bun, and IMC in batch 3. Only a firm that owns a project can write "we hired our contributor". A stranger hired after a portfolio link produces no article. The batch admits "Many L3 stories come from the employer" in its Gaps, but not beside the headline. The best controlled evidence in the earlier work points the other way: third-party ratings helped with *strangers* (Pallais; the South African skill reports; `research/batches/08`, short version 3).
- Fix: "**Most cases we could find are people hired by the project they worked on [G].** That may be because such firms publish these stories. Controlled studies in Batch 8 show that results checked by a third party also help with employers who do not know you."

**S11. The doctorate pattern is mostly built into the lists.** `02`, short version 2.
- Text: "A doctorate was confirmed for 15 of 29 places on the list, and for all nine in chips, power and quantitative finance."
- Those nine come from three lifetime awards that mainly go to professors. Outside them it is **6 of 20 (30%)** [my count from the table]. Three of the six are Kaggle winners. The frame section warns about this; the headline does not.
- Fix: "Formal training was common, but the lists decide much of this. All nine people from lifetime awards (chips, power, finance) hold doctorates. Among the other 20 places it was 6."

**S12. Practice percentages were corrected by the authors in 2018.** `02`, research table.
- Text: "Practice explained 26% of differences in games, 21% in music, 18% in sport, 4% in education and under 1% in professions".
- Evidence: Crossref lists an official [correction](https://doi.org/10.1177/0956797618769891) dated 7 May 2018. A later paper gives the corrected values: **24% games, 23% music, 20% sport, 5% education, 1% professions** ([PMC7461852](https://pmc.ncbi.nlm.nih.gov/articles/PMC7461852), `full`, passage). The 2019 violin paper also uses 23% for music (`full`). The conclusion stands.
- Fix: replace the five numbers and add "(corrected in 2018)".

**S13. The violin line leaves out the group that practised least.** `02`, "The "10,000 hours" rule".
- Text: "the best players averaged 8,224 hours alone by 18, and the merely good averaged 9,844."
- Evidence ([paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6731745/), `full`): both numbers are right, but the gap is not statistically clear (p = 0.36; about 13 people a group). The **less accomplished** group averaged **4,558**. Group differences went with 26% of the variation. Without this, a beginner could conclude that practice does not matter.
- Fix: add "The gap between those two was within chance. Both had about twice the hours of the weakest group (4,558). Hours separate the serious from the rest, not the best from the good."

**S14. The Spanish 2.8x is mostly a before-and-after comparison.** `05`, short version 2.
- Text: "lessons made because viewers asked for them averaged 2.8 times the views of its curiosity videos [F]".
- Evidence ([paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10861978/), `full`): 72,934 against 26,337 is right. But lessons were only 24% of output (excluding "other") before August 2020 and 50% after. By then the channel had 69,829 subscribers and remote teaching had begun. So lessons were released more often to a bigger audience. The spread is as large as the average (63,782). The owners wrote the study.
- Fix: "On one channel, lessons averaged 2.8 times the views of curiosity videos. But most lessons came after the channel had 70,000 subscribers and during remote teaching, so this does not show that lessons are 2.8 times as wanted."

**S15. Recruiter data is refused for shortage but accepted against it.** `01`, short version 5 and A4.
- Text: "US cybersecurity adverts fell 26% in January-September 2026 [F]."
- The fall is confirmed (26.4%, to 235,786 from 320,210; [SecurityWeek](https://www.securityweek.com/us-cybersecurity-job-postings-fall-26-as-ai-security-engineer-demand-soars-/), `search`). But CyberSN is a cyber **recruiting** company [background knowledge], and its figures come from one advert supplier. The file marks down recruiters everywhere else and does not say this here. CyberSN says it cannot tell weaker demand from an unusually strong 2025. In favour of the batch: the total is also below 2024 ([eSecurity Planet](https://www.esecurityplanet.com/cybersecurity/news-us-cybersecurity-job-postings-decline-ai-roles/), `search`).
- Fix: add "(a cyber recruiting firm's count of adverts; below 2024 as well as 2025)". CyberSeek, a separate count, was not compared; say so.

**S16. Civil engineering is missing from the 29 skills.** `01`.
- Evidence: the very report used for grid engineers ranks **civil engineering first**: 318 open jobs per 100 unemployed, against 238 for electrical ([IW report, 28 Oct 2026](https://www.iwkoeln.de/studien/axel-pluennecke-maike-haag-der-regionale-arbeitsmarkt-in-den-ingenieurberufen-perspektiven-in-den-regionen.html), `search`). The batch's own advert test also shows it up 38% in Britain, 48% in Canada and 35% in Australia (`full`). It fits the building boom in `research/`.
- Fix, new row: "**Civil engineering** | 0 1 ? = at least 1 | **b** Germany: 318 open jobs per 100 unemployed in Q3 2026, the highest of all engineering groups. Adverts up over 5% in the US, Britain, Canada and Australia. **c** Not searched | Not separated | Degree; licence for some work". Add to Gaps: "Chosen because of other reports, the list of 29 missed the engineering group with the highest German ratio."

**S17. Nothing tells readers outside the US and EU what they can use.** All files.
- Citizenship gates are listed per job, but work permits are not. New US work-visa rules favour higher-paid jobs from the 2027 fiscal-year draw, which hurts beginners. A $100,000 fee on new H-1B visas was upheld by one court in December 2025 and struck down by another in June 2026; its state on 1 January 2027 is not confirmed ([NatLawReview](https://natlawreview.com/article/h-1b-program-update-dc-court-upholds-presidential-proclamation-dhs-finalizes-wage), [SHRM](https://www.shrm.org/topics-tools/news/talent-acquisition/federal-court-strikes-down-trump-h1b-fee), `search`). `research/REPORT.md` does not cover this either (my text search).
- Fix, new short section in the final report: "**If you live outside the US and EU.** Open to most countries: Codeforces, Kaggle, CodeFest, Prosperity, open-source patches, NLnet, Summer of Code. Mostly closed: US nuclear, defence, submarine and air traffic jobs. A US job offer does not mean a visa: the 2027 draw favours higher pay, and a $100,000 fee is being fought in court. Check the current rule before planning around a US employer."

**S18. Summer of Code: the dates and the experience limit are missing.** `04`.
- The batch calls it a good route and gives no 2027 dates. Organisations apply 18 January to 2 February. **Contributors apply 15 to 30 March 2027.** Applicants must be 18 or over and students or open-source beginners with under two years' experience. Organisations must now publish an AI policy ([Google, 9 Dec 2026](https://opensource.googleblog.com/2026/12/collaborate-code-create-gsoc-2027-is-here.html), [flyer](https://developers.google.com/open-source/gsoc/resources/downloads/GSoC2027Flyer.pdf?hl=ko), `search`). This clashes with the batch's own advice to spend 6-18 months on one project first: too much history may shut you out.
- Fix: add those three facts to the verdict row.

### Minor

**S19.** `02`: "362 competition grandmasters (April 2025)" has no link, and `research/batches/08` gives "~612" for the same month. Batch 3 has 387 for April 2026 (`full`). A Kaggle page shows [362, undated](https://kaggle.com/rankings) (`search`). Fix: "387 in April 2026; other counts run from 362 to 612". The share stays about 0.2%.

**S20.** `01`, finding 3: "Air traffic control had 106,500 applicants for about 2,300 successes". Those are 2017-2022 applicants, and the 2,300 **includes people still in training** ([GAO](https://www.gao.gov/blog/while-thousands-applied-become-air-traffic-controllers-theres-still-shortage-we-looked-why), `search`). Fix: "had 106,500 applicants in 2017-2022, of whom about 2,300 were certified or still training".

**S21.** `01`, medical physics: "277 candidates, 171 matched in 2025" is right ([paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13849008/), `full`). But 348 registered and 277 took part, so the true queue is longer. Also 10 of 181 places went unfilled. Add both.

**S22.** `04` and `05`: Stack Overflow. "About 710 new questions had been asked by 28 November 2026" and "840 in October 2026" do not conflict; they are different months. The full November count is **757** ([FourWeekMBA, API count](https://fourweekmba.com/ai-stack-overflow-questions-fell-99-3-since-chatgpt-to-757/), `search`). I could not find October's 840 a second time. Sources differ on other months too (July: 1,304 or 1,442). Use one line in both: "757 in November 2026".

**S23.** `03`: IIT Madras. The heading says "Maths", but that scheme covers physics, chemistry, biology and informatics in what I saw, and 2025 coverage limits it to Indian nationals and some overseas Indians ([rules](https://ugadmissions.iitm.ac.in/scope/pdf/SCOPE_2026_BR_V1.pdf), [report](https://www.deccanherald.com/amp/story/education%2Fiit-madras-to-create-2-extra-seats-in-ug-courses-for-students-excelling-in-national-intl-olympiads-3439846), `search`). "34 extra seats" are seats offered, not students admitted. Say so.

**S24.** `03`: "in one survey, none of 52 respondents at the largest tech firms said their employer had dropped algorithm questions [E]" has no link, name or date. Add the source or delete it.

**S25.** `04` and `05` clash on effort. Batch 4 says a technical video takes "60-150 h each", as does `research/REPORT.md`. Batch 5 plans **four videos in 13 hours**. Fix in `05` section 7: "These are rough test clips of about 3 hours each, not finished videos. A polished one takes 60-150 hours."

**S26.** `05` section 7: one video a week, all judged "30 days after the last one". The first gets about 51 days and the last 30. Fix: count each video's first 30 days, and alternate gap and popular topics. Two against two can also flip by luck; call it a hint.

**S27.** `04`: Keller Jordan. The claim is supported by one Chinese article, which says Jordan repeated an earlier post saying Muon helped him into OpenAI. Yuchen Jin, an outsider, said the same. OpenAI has not said so ([36Kr](https://www.36kr.com/p/3338821439222025), [AIBase](https://news.aibase.com/news/18953), `search`). L3 is fair. "About 2 months" in section 6 should read "under 2 months after Muon, but after an unknown longer period of earlier public work".

**S28.** `05`: the video résumé row gives "45% to 55.3%". I could confirm "more than 10 percentage points" and 2,021 firms ([IZA 13656](https://docs.iza.org/dp13656.pdf), `search`), not the exact rates. It was published in 2023 in *AEJ: Applied Economics*. Write "by more than 10 points (reported as 45% to 55.3%)".

**S29.** `01`: freelance table. "Demand for *beginners* fell in general" applies **within the skills that AI complements**. Total demand on the platform *rose* after ChatGPT ([abstract](https://doi.org/10.1016/j.jebo.2024.106845)). Add both.

**S30.** `01`: the advert test is described as a check, but V2 passes cleaning, loading and food service. Say plainly: "The test does not find scarce skills; it finds busy, low-pay sectors." Today's gap for three of the eight passes is 0.1 points or less (`full`).

**S31.** `05`, finding 3: "Advanced topics have real but small audiences." Sign-ups were read from undated pages of courses opened in different years, as the table says. Change [F] to [E] and add "on one platform".

**S32.** All files: most facts are `search`. Batch 2's life stories and batch 4's cases are almost all so. Put this in the first lines of any final report, not only in Gaps.

## 2. Fact checks

| # | Claim | Result | Source and mark |
|---|---|---|---|
| 1 | Macnamara 26/21/18/4/<1% | **Out of date**: 24/23/20/5/1% | S12, `full` passage |
| 2 | Elite athletes 1% | Confirmed | [Abstract](https://doi.org/10.1177/1745691616635591) |
| 3 | Violin 8,224 / 9,844; 3,978-14,664 | Confirmed; third group omitted | S13, `full` |
| 4 | Chess: 8 times the practice | Confirmed | [Abstract](https://doi.org/10.1037/0012-1649.43.1.159) |
| 5 | IMO medal line: no detectable effect | Confirmed; the appendix calls it very imprecise | [Draft](https://conference.nber.org/conf_papers/f107877.pdf), [IZA](https://docs.iza.org/dp11977.pdf), `search` |
| 6 | IMO 34% fewer papers, 56% fewer citations | Confirmed | [Abstract](https://doi.org/10.1257/aeri.20190457) |
| 7 | Howell 35% | Confirmed, including "no cash prize" | [Abstract](https://doi.org/10.3386/w23874) |
| 8 | German open-source null, about 7,000 staff | Confirmed in both papers; same finding, count once | OpenAlex abstracts |
| 9 | Apache pay | **18%** is the published figure | S9 |
| 10 | Summer of Code 2026: 1,141 of 15,245 = 7.5% | Confirmed. An organisers' message says 1,142 | [Google](https://opensource.googleblog.com/2026/04/the-journey-begins-meet-the-2026-gsoc-contributors.html), `search` |
| 11 | Prosperity 2025: 22,600 players, 12,600 teams | Confirmed (winner beat 12,620 other teams) | [IMC](https://www.imc.com/us/corporate-news/prosperity-4), `search` |
| 12 | Prosperity 2026: 18,803 teams | Cannot confirm; still one participant | `search` |
| 13 | Anant Consul: win, interview, internship | Confirmed, IMC's own article only. It was his **third** try | [IMC](https://www.imc.com/in/articles/from-prosperity-to-imc-internship-anant-consul-s-journey), `search` |
| 14 | Optiver seven offers | Confirmed for a **different contest** | S4 |
| 15 | Norvig withdrew the claim | Partly. A [Codeforces post](https://codeforces.com/blog/entry/94890) quotes him: "I regret causing confusion here". I did not see "went away" in a second source | `search` |
| 16 | Citadel 115,900 for 350 | Confirmed. A company essay gives 210 interns from 115,000 for Citadel Securities alone | [Hedgeweek](https://hedgeweek.com/news/citadel-expands-elite-internship-pipeline), [Fortune](https://fortune.com/2026/08/18/citadel-internships-get-hired-people/), `search` |
| 17 | Germany 183 / 163 / 157; software dropped | Confirmed. Software had already begun to drop in 2024 | [Agency press release](https://www.arbeitsagentur.de/presse/2026-32-fachkraefte-bleiben-knapp-zuwanderung-gewinnt-weiter-an-bedeutung), `search` |
| 18 | German electrical ratio 238, from 271 | Confirmed by a second document | IW, S16, `search` |
| 19 | Nuclear pay 2.7% against 1.5% | Confirmed, same office only | S3 |
| 20 | Nuclear degrees 454 / 267 / 208 | Confirmed; nothing newer found | [ANS](https://www.ans.org/news/article-5967/orise-report-focuses-on-nuclear-engineering-degrees-and-enrollments), `search` |
| 21 | Cyber adverts -26.4% | Confirmed; one original count | S15 |
| 22 | Medical physics 277 / 171 / 181; 164; 180-270; 33% and 45% | Confirmed | S21, `full` |
| 23 | Air traffic 106,500 and 2,300 | Confirmed; meaning differs | S20 |
| 24 | Spanish channel 72,934 and 26,337 | Confirmed; reading too strong | S14, `full` |
| 25 | Video résumé 45% to 55.3% | "Over 10 points" confirmed; exact rates not | S28 |
| 26 | Stack Overflow counts | November 757 found; October 840 not found again | S22 |
| 27 | vidIQ 40.6 / 7.9 / 1.3% of 61m | Confirmed. It is vidIQ's own index, not all channels | [vidIQ](https://vidiq.com/research/youtube-subscriber-benchmarks-2026/), `search` |
| 28 | AI-learning review, 23 studies | **Misread**: 10 studies | S5, `full` |
| 29 | Muon and OpenAI | Supported, second-hand | S27 |
| 30 | Jacek Kubicki, Hugging Face | Supported by his own profile only. It says the video has about 350,000 views, far from typical; add that | [LinkedIn](https://lu.linkedin.com/in/jacekkubicki), `search` |
| 31 | AI code: 1,786 requests, under 1% merged, two projects 42%; merge rate -18.18% | Confirmed | arXiv 2611.15159 and 2607.04003, `full` |
| 32 | UK AI skill premium 23% | Confirmed. A doctorate carried 33% | arXiv 2312.11942, `full` |
| 33 | Kaggle 197,561 users, 214 contests, 7.8% and 56.6%; 387 grandmasters | Confirmed | arXiv 2608.17111 and 2604.08001, `full` |
| 34 | Brazil oil boom; anaesthesia 95% to 86%, nurses +14.4% | Confirmed | [Abstract](https://doi.org/10.1086/736752), [abstract](https://doi.org/10.1213/ANE.0000000000008328) |
| 35 | No callback test of GitHub links | I also found none. Closest: a CV firm's own LinkedIn test, 13.5% against 7.9% | [Fortune](https://fortune.com/2019/03/28/job-applicants-with-a-comprehensive-linkedin-profile-71-more-likely-to-get-interviews-study-says/), `search`, vendor |
| 36 | Nobody hired because of Tiny Tapeout | I also found none | `search` |
| 37 | OpenAI won both AtCoder 2026 exhibitions | Confirmed. Results did not count in the official standings | [The Decoder](https://the-decoder.com/openais-ai-beats-every-human-at-atcoder-a-top-competitive-programming-contest/), `search` |

**Script.** I downloaded fresh data and reran `scarcity_indeed.py`. The output is **identical** to the saved file. The prose matches it: 8 of 19, 13 of 53, 5 of 53, +46/+44/+37%, 77% against 62%, median run 4 months, longest 23.

## 3. Rescoring

Same written rule, with d applied evenly (neutral if the underlying records are neutral; not neutral if the authors campaign for the field).

| Skill | Batch | Mine | Reason |
|---|---|---|---|
| Nuclear | 3 | **2** | The supply figure is for engineers and the pay figure for all utility staff. Split the row. Operators: a, d. Engineers: c, d |
| Grid and power systems | 2 | **3**, for the broad German group only | b uses federal job records. Protection itself stays **untested** |
| Medical physics | 2 | **1-2** | Certificates come from the exam board (neutral). The retirement count is by authors asking for more pay. Same rule as grid |
| Chip design | 2 | **1** | The pay figure is a job board's. The neutral survey supports none of a-c, so d is not earned. The cell admits this is "Generous" |
| Trading research | 2 | **0-1** | Average cost per head at one firm is not a pay premium for a skill, and nothing is compared. 115,900 applicants point the other way |
| Aircraft maintenance | 2 | **1** | One 2024 contract at one airline. Power line work had similar contract evidence and got 0 for a |
| Mining engineering | 2 | **1-2** | The wanted number (400-600) was presented at a workshop on the lack of mining graduates; who made the estimate is not stated. Check |
| Ship officers, automation | 1 | 1 | Fair |
| GPU, GNC, power electronics | 0 | **Untested** | S1 |

Result: one row at 3, and it is a different row. This shows how little the ranking can bear. **Present it as groups, not as a league table.**

## 4. Bias

- **Old professors.** S11. Nine of 29 places come from lifetime awards. No working chip, grid or trading engineer under 40 is described.
- **Winners only.** All five files admit this. No batch found one documented person who copied a winner's route and failed, except two anonymous posts and one Kaggle medallist.
- **Place.** Shortages: mostly the US and Germany. India, China, Africa and Latin America have almost no job evidence, yet many contest entrants may live there [G].
- **Sellers.** Well flagged for vidIQ, CodePath and Ashby. Not flagged for CyberSN (S15) or the energy department's nuclear office (S3).
- **Case choice.** In `05` the "at least half must be failures" rule is good, but it fixes the failure share in advance. So "11 of those are endings or failures" is not a finding. Say: "the rule required this". The strongest Spanish case sits "outside the rule" yet carries finding 2.
- **Search engine as sampler.** Cases found by typing "hired because of" return successes.

## 5. Contradictions

| Where | Clash | Settle it as |
|---|---|---|
| `03` / `04` | Apache 18% / 13-27% | 18% |
| `04` / `05` | Zeloof L3 / L1 | L1 |
| `04` / `05` | Stack Overflow 710 / 840 | Different months; use 757 for November |
| `02` / `03` / `research/08` | Grandmasters 362 / 387 / 612 | 387, April 2026 |
| `04`, `REPORT.md` / `05` | 60-150 h a video / about 3 h | S25 |
| `01` / `METHOD.md` | Point d worded differently | S2 |
| `04` / `research/08` | Checker decides / third-party scores help | S10 |
| `REPORT.md` / `04` | A Tiny Tapeout chip is the suggested chip proof; job value "**unproven**" | Keep as an exercise, and say no hire was found |
| `02` / `04` | "Get scored by someone else, often" is rated Moderate for *learning*; batch 4 finds scores rarely decide *hiring* | Not a true clash; say which goal each serves |

## 6. Omissions that change what a reader does

1. **Internships, apprenticeships and placements.** Batch 1 says the hard part is "getting through the gate". Batch 2's best job-training evidence is paid apprenticeship, and CodePath puts internships at 35%. No batch treats them as a route. Add one row: "Paid placement or apprenticeship: L4, one US programme (LaunchCode); the apprenticeship part did most of the work".
2. **Hiring outlook, 30 December 2026.** 34% of US employers in one college-hiring survey plan more entry-level hires in 2027, 56% the same and 10% fewer. Engineering services and construction are strong, information weak. AI skills were among the traits **least** often sought ([NACE, via Fortune](https://fortune.com/2026/12/30/employers-plan-more-entry-level-hiring-in-2027-gen-z-jobs-nace-report/), `search`). These are plans, not hires.
3. **Work permits** (S17) and **Summer of Code dates** (S18).
4. **Civil engineering** (S16).
5. **Costs of the gates.** Batch 1 lists gates without price or length for most jobs. A reader choosing between a 4-year paid apprenticeship and a degree plus residency needs both.
6. **Scarce is not the same as reachable.** Batch 1 finds that experienced people are short. The report should say what a beginner does with that: enter a related job that gives the experience. Otherwise the scarcity list is not usable.

## 7. Predictions

| Prediction | Theirs | Mine [G] | Problem |
|---|---|---|---|
| A1 Germany 157 or fewer | 60% | 62% | Fair. Three counts only. Name the page; later revisions could change it |
| A2 German ratio over 200 | 75% | 72% | Fell 33 points last year; the same fall gives 205. Close to the line |
| A3 US manufacturing pay above average | 72% | 68% | Gap is only 0.6 points. State the sector name and decimals used |
| A4 Cyber adverts below 320,210 | 80% | 88% | Uses the record 2025 level, so it is easy. Better: above or below **235,786** (I give 50% below). CyberSN may restate |
| Codeforces third 4000 | 80% | 82% | May already be decided. I could not verify who has reached it. Check before publishing |
| *Science* critique | 35% | 40% | "Formal critique" is loose; online eLetters could count. Say "Technical Comment or correction" |
| Stack Overflow survey over 44% | 85% | **Drop it** | The 2026 survey came out in October. Coverage reports 52.7% of learners used AI code tools ([IT Brief](https://itbrief.com.au/story/stack-overflow-survey-finds-developers-wary-of-ai-tools), `search`). Largely known already |
| C1 Prosperity 5 registration | 85% | 88% | Ran each spring 2024-2026. No 2027 page found yet. Fine |
| C2 ICPC in Dubai 4-9 April | 80% | 83% | The official banner shows these dates; older pages still say November 2026. Fine |
| C3 AI equals best team | 65% | 62% | "An AI lab reports" allows self-marked, unofficial runs. Require the organiser's confirmation or official time limits |
| C4 Identity-checked rating | 12% | 5% | Nothing but a user proposal |
| GSoC under 23,371 proposals | 68% | 70% | Fair. Rests on the cap of two; I could not confirm the cap |
| NeurIPS over 30,709 | 72% | 78% | Up 42% last year. "Valid" papers is a definition NeurIPS can change |
| SO under 1,000 in June 2027 | 90% | **97%** | November was already 757 and falling 86% a year. No information. Use under 400 (I give 60%) |
| SO under 840 in October 2027 | 85% | **97%** | Already beaten in November. Same fix, and it repeats the row above |
| Chegg Q1 2027 below $63.3m | 90% | **98%** | Chegg guided Q2 2026 to $49-50m ([Yahoo](https://finance.yahoo.com/markets/stocks/articles/chegg-q1-earnings-call-highlights-180431194.html), `search`). Already decided in practice. Drop |
| Five or fewer topics "unmet" | 85% | 65% | The writer chose both the rule and the topics. The rule leans towards passing test 2 (section 8). `YOUTUBE-RULES.md` itself gives six or more 15%. Void wording is fine |

## 8. `YOUTUBE-RULES.md`, before it is run

I did not run it or open YouTube. No data has been seen, so dated changes are still allowed under its own "Changes" section.

**Y1 (Major, counted in S-list total as part of the test review). The controls cannot catch a false "unmet".** Controls use broad searches ("arduino project step by step"). Candidates use narrow ones ("motor current loop tuning oscilloscope"). Narrow words pull in off-topic results on any subject, so candidates fail R (on topic under 60%) by construction and controls do not. All six controls can score "crowded" while the rule is still wrong about every niche.
- Fix: add four **matched narrow controls with known good supply**, such as `eigenvectors change of basis worked example`, `bayes theorem medical test worked example`, `excel index match two criteria example`, `arduino pid motor encoder example`. Throw the test out if two or more of these ten controls score "unmet".

**Y2. Test 2 is one measure counted twice.** If most results are over 3 years old (O), few are under 18 months (N). One fact, age, gives the two passes needed. The file says "Old is not bad", and the rule then treats it as bad.
- Fix: "Test 2 passes only if R is under 60% **and** at least one of O or N passes." Report O and N as one sign.

**Y3. A truly empty topic cannot win.** V is the middle views of videos that exist. If nothing good exists, V is low and the topic is "Unproven". The test finds *old and popular* topics, not missing ones.
- Fix: state this under "What it tests". Add: "If S is at least 4 and fewer than 5 videos are on topic, report **No supply seen**, a fourth verdict."

**Y4. No minimum count.** With 10-20 videos and R at 20%, every middle value rests on 2-4 videos.
- Fix: "With fewer than 5 on-topic videos, V, O and K are not scored."

**Y5. Small-channel wins are easy for older videos.** A video up to 3 years old is compared with about 15 *recent* uploads, which have had weeks. Three times the middle is then normal. Shorts in the feed add noise either way.
- Fix: compare views per year, leave out feed items under 60 days old and Shorts, and require at least 5 items.

**Y6. Crowded topics fail test 3 for the wrong reason.** Big channels fill the first 10 results there, so small ones are not seen. Throw-out rule 2 compares shares that are not comparable. 10,000 views is also a high bar in a niche and a low one in Python.
- Fix: keep 10,000 but report K beside W, and read W only against the four matched controls.

**Y7. Stems are uneven.** `uvm` is also a university, `510k` a number, `oow oral` rare. Suggestions depend on the letters typed.
- Fix before the run: `uvm verification`, `510k submission`, `officer of the watch oral`.

**Y8. The stability check is nearly empty.** Two runs 20 hours apart will show the same old videos and rounded views. It will almost always pass.
- Fix: second run 7 days later, plus a second wording for six topics.

**Y9. Topic 18** mixes languages and uses a different region, so its S, R and V are not comparable. Report it alone.

**What is good:** rules dated first, raw data saved, no re-weighting, blind on-topic coding, "stop and report" if blocked.

## 9. The three claims most likely to mislead a beginner

1. **"Only one of 29 skills reaches "Scarce" ... nuclear plant work".** A beginner hears "study nuclear, and skip GPUs, control and power electronics". The first rests on one year of sector pay. The second rests on no data at all (S1, S3).
2. **"Strongest for a PhD" and "the letter matters more than the paper".** A reader may stop writing up work. No source compares the two (S6).
3. **"One contest by the trading firm Optiver is reported to have produced seven direct offers".** It was an older contest, from about six years ago, and the route table sends readers to a different one (S4). Close behind: the violin line, which reads as if practice does not matter (S13).

## 10. What passed

- The advert script, its output and its prose.
- Every number I checked in papers opened in full, apart from the 2014 percentages (since corrected) and the count of learning studies.
- Honest treatment of the Codeforces "88.8%" study, Norvig, the 2025 late-specialising review and "1 in 700 hires". I did not find over-claiming there.
- The negative findings I retested: no callback test of GitHub links, no Tiny Tapeout hire.
- Batch 5's main message, that no topic is shown to be unmet, is the most careful headline in the set.

## 11. What I did not check

Skills-based hiring (1 in 700), CodePath, NLnet's 14%, MATS and Anthropic fellowship claims, the Zed and GitLab stories, most life-story rows in batch 2, Coursera and Udemy counts, TubeStats shares, AIR income data, Codeforces share tables and the PetFinder case. I did not open `world/sealed/`, YouTube or BLS pay data. I am the same kind of AI as the authors, so my agreement is weak evidence.
