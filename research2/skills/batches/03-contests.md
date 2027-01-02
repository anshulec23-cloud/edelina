# Batch 3: Contests as public proof

Written 2027-01-01. Labels [F]/[E]/[G], marks `full`/`abstract`/`search` and levels L1-L4 follow `METHOD.md`. It extends batch 08 in `research/` and does not repeat it. Most contest sites cannot be opened from here, so contest rules and dates are `search` and should be re-checked with the organiser.

## Short version
1. **"No study links contest results to hiring" needs rewording, not reversing.** I found one study that links Codeforces activity to jobs, but it is weak. I found better studies on nearby outcomes: start-up contests and money, robotics teams and STEM jobs, maths medals and research. I found **no credible study showing that a contest result causes a job offer**.
2. **The best test points to talent more than the medal.** Maths olympiad scores go with later research. But students just above a medal line did not do detectably better than those just below it [F, `search`]. The estimate is imprecise, so a modest medal effect is not ruled out.
3. **The one place where winning itself clearly pays is start-up competitions.** Winning a round raised the chance of outside funding by about 35% [F, `abstract`]. The gain was largest for narrow winners who got no cash, so the stamp mattered more than the money.
4. **Contests that an employer runs to recruit give the clearest path.** IMC names a winner who was then interviewed and hired as an intern. These are tiny shares, and nearly all such contests need current student status.
5. **AI now beats the best humans in coding contests and matches them in maths.** OpenAI's system won both AtCoder world finals exhibitions in 2026. Official cheating removals on Codeforces are low (0.18% to about 3%), but the study that counted them says they show only part of the problem.
6. **A famous claim against contests was withdrawn.** Peter Norvig said contest winners did worse in their jobs at Google. He later wrote that the link vanished with more data.
7. **Platforms die and take the proof's value with them.** Google's three contests, Topcoder Open, Quantopian and now the AIMO maths prize have all ended.

## 1. Is there any study? (the L4 question)
"Regression discontinuity" means comparing people who just made a cut-off with people who just missed it. They are nearly alike, so a later gap is probably caused by the prize.

| Study | Who was compared | Result | What it does **not** show | Mark |
|---|---|---|---|---|
| [Agarwal & Gaule, AER: Insights, 2020](https://doi.org/10.1257/aeri.20190457) | Maths olympiad (IMO) contestants, including those just above and below medal lines | Teenage scores go with later maths output. Poorer-country contestants published 34% less and were cited 56% less than equally strong rich-country ones. **Crossing a medal line had no detectable effect** ([2018 draft](https://conference.nber.org/conf_papers/f107877.pdf)) | Jobs or pay. A later appendix calls the medal estimates "very imprecise", so this is "not found", not "proved zero" | `abstract`; medal-line result `search` |
| [Howell, NBER 2017](https://doi.org/10.3386/w23874) | 87 start-up contests; narrow winners against narrow losers | Winning a round: **about 35% higher chance of outside finance**, strongest without cash | Hiring. One version calls the effect small beside judges' rank | `abstract` |
| [Swiss venture contest, 2026-06](https://doi.org/10.1007/s11187-026-01234-3) | About 1,000 start-ups | Winning helps on average. The stamp lasts only where judges can assess quality; the cash effect is short | Hiring | `abstract` |
| [FIRST robotics, Brandeis final report](https://heller.brandeis.edu/cyc/reports/the-first-longitudinal-study-final-report.pdf) | Team members against classmates in the same schools | 63% against 42% later working in broadly defined STEM | Members chose to join, so interest may explain it. About **taking part**, not winning | `search` |
| [Akib et al., 2025](https://arxiv.org/abs/2508.00772) | 625 Codeforces users sorted into four "job status" groups | Higher best rating went with better job group; model accuracy 88.8% | See below | `full` |
| [Gold medals on a machine-learning contest site, Management Science, 2026-10](https://doi.org/10.1287/mnsc.2024.07419) | Narrow gold winners against near misses | Gold winners then **compete less** and post and share code more. Silver and bronze: no clear effect | No employer is seen | `abstract` |
| [Apache open-source rank, 2013](https://doi.org/10.1287/isre.2013.0474) | Programmers followed for six years | Higher earned rank went with up to 18% higher wages | Not a contest; link, not cause | `abstract` |

**Why the Codeforces study does not settle it.** I read the full paper. It does not say how the 625 people were found or how their jobs were checked. The groups mix facts and opinions ("Needs further practice", "Ready for top tech companies"). Only 58 people are in the top group. There is no control for university or degree. Two papers it cites for "better job outcomes" have titles about students' exercise habits and course results, not jobs. Verdict: **Weak**. It shows a pattern, not a benefit.

**Indirect sign that people use reputation to get jobs.** Stack Overflow users cut reputation-earning activity by 23.7% after finding a new job, but other activity by only 7.4% ([2019](https://doi.org/10.1287/mnsc.2018.3264), `abstract`) [F]. That shows belief, not employer behaviour.

**Norvig correction.** He said in a 2015 talk that winning contests was a negative sign for Google staff. He later said this held in a small early data set and [went away with more data](https://erikbern.com/2015/04/07/norvigs-claim-that-programming-competitions-correlate-negatively-with-being-good-on-the-job) (`search`). Even the first result was among people already hired, which can create a false negative link. Do not use the claim either way.

**Coding-test firms.** I found no independent study tying HackerRank or CodeSignal scores to job performance. Codility's 0.47 is [the seller's own figure](https://daily.dev/blog/technical-screening-tools-codility-vs-hackerrank-vs-codesignal/) (`search`) [E].

## 2. Route by route
"Share" uses the best count I could find. Entry is free unless stated. Organisers almost never publish hours.

### Coding contests
| Route | Entrants and levels | Who notices, and evidence |
|---|---|---|
| **Codeforces** (open to all) | 2024 user count: median 1143; rating 1900 = top 6%; 2400 = top 0.8%; 3000 = top 0.07% ([post](https://codeforces.com/topic/127427/en5), `search`) [E]. **Live check, 2 January 2027, official data [F]: 2.95% of recently active users are at 1900 or more and 0.38% at 2400 or more** (4.55% and 0.70% ever reached them). See `tests/LIVE-CHECKS.md` | Trading firms and some start-ups. **L2.** No firm was found that publishes a rating cut-off |
| **ICPC** (university teams) | 73,083 students at 3,424 universities in 103 countries in 2024-25, including workshops and outreach ([fact sheet](https://icpc.global/static/media/ICPC-Fact-Sheet-2025.38e5ecab.pdf), `search`) [F]. About 140 teams of three reach the finals (background knowledge, not checked), so roughly 0.6% | Trading firms. **L2** |
| **IICPC CodeFest** (current undergraduates and master's students, any country) | Organiser says 15,000+ students for up to 90 final seats = 0.6% | Finalists enter hiring processes at Jane Street, Citadel, Optiver, HRT, IMC, Jump and Rubrik ([post](https://codeforces.com/blog/entry/159985), `search`). **L2.** A commenter says firms still hire only people who would have got in anyway |
| **IOI** (school pupils in national teams) | A few per country per year | Cognition's three founders are IOI gold medallists. In March 2024 it said its team of 10 held [10 golds](https://en.wikipedia.org/wiki/Cognition_AI) (`search`). **L1**: a firm describing its team is not a hiring reason |
| **AtCoder, LeetCode** | No current distribution or hiring threshold found | **L1** in what I could see |

### Maths
| Route | Entrants and levels | Who notices, and evidence |
|---|---|---|
| **IMO** | 666 students in 2026, seven perfect scores ([report](https://standardmedia.co.ke/business/sci-tech/article/2001553533/ai-catches-up-with-humans-to-score-100pc-at-top-maths-contest), `search`) [F]. National selection is the real filter | Universities and trading firms. Among 2,785 medallists (1986-2005), over three quarters of non-academic jobs were in software or economics and finance ([2024](https://doi.org/10.1007/s11192-024-05042-y), `abstract`). Citadel reportedly takes [tens of olympiad competitors](https://www.efinancialcareers.com/news/2023/08/citadel-olympiad-hiring) as interns a year (2023, `search`). **L4, but that study found no detectable effect of the medal itself. L2 for hiring** |
| **Indian olympiads to IIT seats** | IIT Madras: [34 extra seats](https://news.careers360.com/iit-madras-launches-olympiad-quota-scope-jee-advanced-not-required/amp). IIT Kanpur: [5 students](https://news.careers360.com/iit-kanpur-admission-5-students-science-maths-olympiad-without-jee-advanced-btech-bs-computer-science-engineering/amp) reported for 2025, later reported as 14 (all `search`) [F] | The college admits on the result, without JEE Advanced. **L2: a written admission rule, which is stronger than one person's story.** These are seats offered, not students admitted. Coverage limits IIT Madras's scheme to Indian nationals and some overseas Indians, and it covers several sciences, not only maths |
| **Putnam** (undergraduates) | 4,329 entrants at 487 institutions in December 2025; median 2 of 120 ([MAA](https://maa.org/news/results-of-the-86th-william-lowell-putnam-mathematical-competition/), `search`) [F]. A published top 500 = top 11.5%; five Fellows = 0.1% | Graduate schools and trading firms by reputation. I found no outcome study. **L1** |

### Kaggle and AI prizes
| Route | Entrants and levels | Who notices, and evidence |
|---|---|---|
| **Kaggle** | 387 Competition Grandmasters in April 2026; Masters about six times as many ([paper](https://arxiv.org/abs/2604.08001), `full`). Batch 08 notes a conflicting higher count | Nvidia employs 15, Rist 9 and H2O 7. The same paper says evidence on job results "remains limited". **L2, and L3 only for a few old cases** |
| **ARC Prize** | 2025: 1,455 teams, 15,154 entries ([paper](https://arxiv.org/abs/2601.10904), `full`); top three = 0.2%. 2026: first grand prize, [91.25%, $427,500](https://x.com/arcprize/status/2128934883800109490) (`search`) | AI labs. **Sequence only:** Jeremy Berman topped a public ARC board, then worked at Ndea and Reflection AI ([profile](https://thursdai.news/guests/jerber888), `search`). Nobody is quoted giving the reason |
| **AIMO maths prize** | Round 1: 1,161 teams. Round 3 closed April 2026, five winning teams | **Closed.** Sponsor XTX [ended the prize](https://www.aimoprize.com/updates/2026-09-16-update-on-xtx-markets-ai-philanthropy.md) in September 2026 without the grand prize (`search`) |
| **Vesuvius Challenge** | Three winners shared $700,000 in February 2024 | Press and funders. Two of the winners already had strong places (a SpaceX internship, a Berlin doctorate) **before** winning ([report](https://www.freethink.com/robots-ai/vesuvius-challenge), `search`), so the prize may not explain later success |

### Trading-firm contests
| Route | Entrants and levels | Who notices, and evidence |
|---|---|---|
| **IMC Prosperity** (enrolled students, 18+) | 2025: 22,600 players, 12,600 teams ([IMC](https://www.imc.com/us/corporate-news/prosperity-4)). 2026: [18,803 teams](https://sg.linkedin.com/in/coentanye), one participant's figure. Top 25 = 0.1-0.2% (all `search`) | IMC. **L3**, see section 3 |
| **WorldQuant IQC** (18+) | [140,000+ registrations](https://www.worldquant.com/ideas/worldquant-brain-launches-the-2026-international-quant-championship/) in 2026. The 2025 finals took 12 teams, the [top 0.02%](https://businesswire.com/news/home/20251005939788/en/WorldQuant-Announces-the-Winners-of-the-2025-International-Quant-Championship) (`search`) | WorldQuant "may" consider top people for consulting or jobs. **L2** |
| **Optiver Ready Trader Go** | 16 finalist teams in 2023; entrants not found | No offer count found. Its predecessor, **Ready Trader One** (about 2020-21), had 101 active entries in the last public round and [seven direct offers](https://issuu.com/aage247/docs/innovation_-_private_sector_issuu/s/10740684), according to one trade magazine (`search`, single source). **L2** |
| **Citadel / Correlation One datathons** | Entry by application and a 60-minute quiz; $15,000 prizes | "Recruiting opportunities" ([page](https://www.citadel.com/careers/programs-and-events/datathons), `search`). **L2** |
| **Jane Street** puzzles, trading contest, chip and FPGA contests | 200+ entries to its first [FPGA challenge](https://blog.janestreet.com/advent-of-fpga-challenge-2025-results/), three main prizes = about 1.5% (`search`) | Solvers' names are public. I found **no** first-hand case of a puzzle solver being hired. **L1** |
| **Numerai** | Entrants not found. Monthly payouts of about $182,000-$357,000 were reported in [recent updates](https://blog.numer.ai/numerai-monthly-numercon-agents-staking-risk-1m-nmr-buyback/) (`search`) | It pays, but you put your own tokens at risk. Not a hiring route in what I found. **L1** |

### Security, forecasting, robotics, chips, hackathons
| Route | Entrants and levels | Who notices, and evidence |
|---|---|---|
| **CTFs** (hacking puzzles) | DEF CON CTF 2026: 686 scored teams ([Berkeley](https://rdi.berkeley.edu/blog/sagectf), `search`) | KPMG and PwC say they use them [to find recruits](https://www.darkreading.com/careers-and-people/how-capture-the-flag-competitions-strengthen-the-cybersecurity-workforce/a/d-id/1335246) (`search`, old). **L2.** No named winner hired for it was found |
| **Bug bounty** | HackerOne got [46,947 reports in March 2026](https://dev.to/dmaxdev/ai-bug-bounty-in-2026-76-more-reports-programs-shutting-down-1a59), up 76% in a year (`search`) | The company whose bug you found. No named hire found. **L1** for jobs; it does pay cash |
| **Forecasting** | Original Superforecaster cut: top 2% | Leonard Barrett placed 7th of almost 7,000, became a Superforecaster and [left real estate](https://fas.org/expert/leonard-barrett/) to forecast full time (`search`). **L1-L2**: no hirer gives the reason |
| **Anduril AI Grand Prix** (drones) | 3,000+ teams, 10 finalists = 0.3% | Offered one job plus cash. Normal job and work-permit rules still apply. **L2** |
| **Hackathons** | No usable entry-to-job count | Reworkd began as a [student hackathon project](https://medium.com/nwplusubc/meet-reworkd-ai-2d821bb455bd) and reached Y Combinator (`search`). Batch 08: only about 5% of projects lasted five months. **L1** |

## 3. Named cases, both ways
| Worked | Did not, or cannot be credited to the contest |
|---|---|
| **Anant Consul** won Prosperity 3 on a third try, was offered an interview, passed it and became an intern ([IMC](https://www.imc.com/eu/articles/from-prosperity-to-imc-internship-anant-consul-s-journey), `search`). The win bought an **interview**, not a job. Source is the employer's own marketing | **The first Prosperity winners** had announced no internship or job when a [trade site checked](https://www.efinancialcareers.com/news/imc-trading-competition-internships) (`search`). Two members of the *third*-placed team went to Jane Street and Geneva Trading, and a member of the top US team to Radix. So first place was not the key. Silence also does not prove they had no offers |
| **H2O.ai** hired Marios Michailidis and three other Kaggle grandmasters. **Gilberto Titericz** moved from Brazil to Airbnb ([Wired, shared link](https://cur.at/WXf7B6L), `search`, late 2010s) | A doctorate holder who won a prize-paying Kaggle gold wrote that [the time was better spent elsewhere](https://medium.com/mitb-for-all/in-the-money-kaggle-gold-what-it-brought-me-ed36a0ebaec6) for a career (`search`) |

## 4. Failures
**Cheating and disqualification**
- **Kaggle, PetFinder (2019-20).** The winning team hid leaked test answers in its code. It was disqualified. Pavel Pleskov was banned and [lost his job at H2O.ai](https://www.theregister.com/2020/01/21/ai_kaggle_cheat/) (`search`). He said he did it for the points, not the money. The proof that got him noticed also made the fall public.
- **Kaggle deepfake contest (2020).** The first-placed entry was removed over [unclear data rules](https://forums.fast.ai/t/kaggle-dfdc-failure/73211), not proven cheating (`search`). Honest work can also be lost.
- **HackMIT (2014).** [Two of eight finalists](https://www.thetech.com/2014/11/07/hackmit-v134-n53) were disqualified; one had reused an older project (`search`).
- **Salesforce (2013).** The $1m winner had used earlier code. The firm said this was allowed, then [paid the runner-up $1m too](https://www.infoworld.com/article/2183227/salesforce-com-completes-hackathon-review-awards-second-1-million-prize-2.html) (`search`).
- No 2025-26 Kaggle, IMC, IQC or Citadel scandal turned up. They may simply not be indexed.

**Closed platforms**
- Google [ended Code Jam, Hash Code and Kick Start](https://en.wikipedia.org/wiki/Google_Code_Jam) in 2023. Topcoder Open's [last edition was 2023](https://codeforces.com/blog/entry/113201). Quantopian [shut in 2020](https://www.efinancialcareers.com/news/2020/11/quantopian-shutdown) after its fund did badly, and users had until 14 November to save their work (all `search`).
- The Kaggle paper behind batch 08 (`full`) says medals from a dropped contest format age out while still being displayed at face value.
- Meta Hacker Cup held 2025 finals, and a human beat the best AI entry [by one point](https://codeforces.com/blog/entry/149344) (`search`). I found no 2026 result.

**Unpaid or poorly paid work.** WorldQuant does not publish how it pays contest "consultants". Posts quoted by a trade site range from [$100 over four months to $2,500 over two](https://www.efinancialcareers.com/news/quant-side-hustle) (`search`).

## 5. What AI has changed
| Arena | Evidence | Meaning |
|---|---|---|
| Coding, top level | ICPC 2025: OpenAI solved [12 of 12](https://venturebeat.com/ai/google-and-openais-coding-wins-at-university-competition-show-enterprise-ai), the best humans 11 (background, not checked). AtCoder 2026 finals: OpenAI [won both exhibitions](https://www.understandingai.org/p/an-openai-model-crushed-top-human); a human had won the heuristic event in 2025 (`search`) | An unwatched online result no longer proves that you wrote it |
| Codeforces | Rule of [2024-09-14](https://codeforces.com/blog/entry/133941) bans AI for core logic (`search`). Across 336 contests, removals were 2-3% in the easiest divisions, 1.8% in Div. 2 and 0.18% in Div. 1, with no jump after the rule. Clock-like solving times rose sharply ([CHI 2026](https://arxiv.org/abs/2509.15867), `full`) | Official counts show "only a narrow slice". The authors say timing patterns are not proof against any one person |
| Ratings | In one user's group of about 746 accounts, the average change per contest fell to **-14 in Q2 2026**; 1900+ users lost a median 125 points ([post](https://codeforces.com/blog/entry/157533), `search`) [E] | This is **deflation**, not inflation, for steady players. The author cannot separate AI from other causes |
| Maths | Two Chinese systems were reported at [42 of 42](https://www.newsbytesapp.com/news/science/for-first-time-ai-scores-100-at-international-mathematical-olympiad/story) on IMO 2026 (`search`). IMO pupils still sit in a supervised room | Supervised results keep their meaning. Take-home ones do not |
| CTFs | In a live event with 41 human participants, the best self-running agent would have placed second, for about $96 ([study](https://arxiv.org/abs/2602.20446), `full` in part) | Puzzle CTFs are badly damaged. At another 2026 event the only full clear was [by a human team](https://www.helpnetsecurity.com/2026/08/27/ai-ctf-security-teams/) (`search`) |
| Kaggle | Medals kept most of their predictive value (batch 08) | Hidden test data protects the score, but not who or what did the work |
| Advent of Code | The public leaderboard was [removed in 2025](https://adventofcode.com/about). Stress and load were the stated reasons; AI added to them (`search`) | One free proof route is gone |

**What firms changed.** In-person rounds are returning at Google, Cisco and McKinsey, according to [trade press](https://www.entrepreneur.com/business-news/google-mckinsey-reintroduce-in-person-interviews-due-to-ai/496041) (`search`). Some firms now expect AI use in interviews. My guess is that contest **practice** still helps in the room, even if the online **rating** counts for less [G]. (A survey figure given here before was removed because its source was not recorded.)

## 6. Eligibility traps
- **Student status.** CodeFest, Prosperity and the datathons need current enrolment. Top-25 Prosperity teams must prove it. Citadel's North American event wanted students at US or Canadian universities graduating between December 2026 and June 2028.
- **Earlier success.** Past Prosperity winners can play, but their new team cannot be ranked. IMC bars people holding an IMC offer. Optiver barred anyone who had accepted an offer from a direct competitor.
- **Country.** Russian teams were reportedly [barred from the AI Grand Prix](https://www.breitbart.com/tech/2026/02/01/palmer-luckeys-anduril-launches-ai-grand-prix-drone-racing-competition-with-jobs-for-the-winners) (`search`; rules page not opened). Kaggle hosts set their own prize limits; a 2017 US government contest [drew criticism](https://undark.org/2017/07/03/kaggle-data-science-dhs/) for this (`search`).
- **Age and visas.** IMO and IOI are for pupils; Prosperity and IQC need 18. A job prize is not a visa.

**2027 dates actually announced (all `search`)**

| Date | Event |
|---|---|
| 31 January; 7 March; 9-12 April | [CodeFest](https://codeforces.com/blog/entry/159985) prelims (one 3-hour paper), regionals, finals in Chennai |
| 4-9 April | ICPC World Finals, Dubai, [moved from November 2026](https://codeforces.com/blog/entry/159358). The next finals are expected around September |
| 16-26 July | [IMO, Budapest](https://www.imo-official.org/); one calendar still says "to be confirmed" |

**No 2027 date found:** Prosperity, IQC, AI Grand Prix, ARC Prize, Meta Hacker Cup, Ready Trader Go. Batch 08 covers Jane Street's chip contest (18 January) and Tiny Tapeout (8 March).

## 7. Gaps
- **Denominators.** No firm publishes how many contest entrants it interviews, hires or rejects. This is the biggest hole. Every success story comes from a winner or an employer.
- **Strong performers who got nothing.** I searched for ICPC medallists and grandmasters who could not find work and found no documented case. That reflects silence, not safety.
- **Not found after searching:** AtCoder's hiring service, LeetCode tier shares, Jump and Hudson River contests, IOI 2026 AI results, team counts for Jane Street's Kaggle contests, and careers of Putnam Fellows.
- **Barely searched:** Quantiacs, RoboCup, DARPA challenges, China's informatics olympiad.

## 8. Candidate predictions
| # | Prediction | Chance | Settles, source | Disproved if |
|---|---|---|---|---|
| C1 | IMC opens registration for a fifth Prosperity | 85% [G] | 2027-05-31, IMC site | No registration page by then |
| C2 | The ICPC finals in Dubai start between 4 and 9 April 2027 | 80% [G]; it has moved once | 2027-04-30, ICPC site | Moved, cancelled or held elsewhere |
| C3 | An AI lab or the organiser reports an AI solving at least as many of those finals' problems as the best human team | 62% [G]; needs a lab to take part | 2027-05-31; the organiser must confirm it, or official time limits must apply. Void if C2 fails | No such report |
| C4 | Codeforces starts a separate official rating for identity-checked users | 6% [G]; so far only a user proposal | 2027-12-31, announcements | None launched |

## 9. Verdict table
Shares count different things (teams, students, registrations), so do not rank by them.

| Route | Share reaching the noticed level | Who notices | Highest level found | AI damage so far | Verdict |
|---|---|---|---|---|---|
| Codeforces | About 3% of users are at 1900 or more, 0.4% at 2400 (January 2027). The noticed level is a guess [G] | Trading firms, some start-ups | L2; one weak comparison study | High for online ratings | Good training; weak as proof alone |
| ICPC, CodeFest | About 0.6% reach finals | Trading-firm sponsors | L2 | Low in supervised rounds | **Worth it for current students** |
| IMO, IOI | Well under 1% of those who try [G] | Universities, trading firms, founders | L4, no medal effect found; L2 for admission | Low: supervised | Strong but only for pupils; no extra medal effect was found |
| Putnam | Top 500 = 11.5% | Graduate schools, by reputation | L1 | Low: supervised | Plausible, unproven |
| Kaggle | 387 grandmasters in total | Nvidia, H2O, Rist, some data teams | L2; L3 in a few old cases | Medium | Use recent results with a clear write-up |
| ARC and similar AI prizes | About 0.2% win | AI labs | Sequence only | High: AI does much of the work | High risk; open code matters more than rank |
| IMC Prosperity | 0.1-0.2% in top 25 | IMC, other trading firms | L3, few cases | Unknown | **Best-documented trading route; wins an interview** |
| Optiver Ready Trader Go | Unknown; the seven reported offers were from an older contest | Optiver | L2 | Unknown | Good if it returns |
| WorldQuant IQC | 0.02% reach finals | WorldQuant | L2 | Unknown | Practice; poor odds and unclear pay |
| Jane Street puzzles | Unknown | Jane Street, claimed | L1 | High: take-home | Fun; do not count on it |
| Numerai | Unknown | Itself | L1 | Unknown | Money at risk, not a hiring route |
| CTF | No agreed level | Consultancies, security firms | L2 | High | Learn from it; publish real findings |
| Bug bounty | Low (batch 08) | The affected company | L1 for jobs | High: report floods | Proof if credited; shrinking |
| Forecasting | Top 2% | Good Judgment, think tanks | L1-L2 | High | Small job market |
| Robotics, drones | 0.3% reach finals | Anduril; universities | L4 for taking part; L2 for hiring | Low: physical | Good learning; few seats |
| Chip contests | About 1.5% win a prize (one contest) | Jane Street, chip community | L1 | Low once the chip is real | Promising, unproven |
| Hackathons | Unknown | Sponsors, accelerators | L1 | High for prototypes [G] | Meet people; weak proof |
| Start-up contests | Varies | Investors | **L4 for funding** | Unknown | **Best causal evidence, for companies only** |

**What this means for choosing.** Prefer contests that (1) are supervised or scored on hidden data, (2) are run by someone who hires, and (3) leave a written record you can explain aloud. Treat a good result as a way to get an interview [G]. This would change if a firm published interview and offer rates for entrants against similar non-entrants.
