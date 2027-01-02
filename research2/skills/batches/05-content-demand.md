# Batch 5. Which YouTube and online content has unmet demand?

Written 2027-01-01. Labels and marks follow `METHOD.md`: [F] reported fact, [E] estimate, [G] guess. `full` = page or data opened, `abstract` = abstract or first pages only, `search` = only a search summary seen.

## Short version
1. **No topic here is shown to be unmet demand.** Not one passed all three tests. This is desk research: YouTube could not be opened. `tests/YOUTUBE-RULES.md` holds a test fixed in advance.
2. **The closest case is worked electricity lessons in Spanish.** On one channel, lessons averaged 2.8 times the views of curiosity videos [F]. But most lessons came after the channel had 70,000 subscribers and during remote teaching, and the channel's owners wrote the study. So it does not show that lessons are 2.8 times as wanted.
3. **Advanced topics have real but small audiences.** A beginner power electronics course has about 140,000 sign-ups. An advanced one in the same field has 4,600 [E: one platform, undated pages, courses of different ages].
4. **"Translate good lectures" is a weaker gap than it sounds.** India's NPTEL reports 49,876 translated hours, and YouTube now dubs videos by itself in 27 languages [F].
5. **Expect little money.** In one company's data, small channels typically earned $88 in their first full month of adverts and $32 in the sixth [F].
6. **AI is taking simple question-and-answer traffic first.** Stack Overflow fell from 207,000 questions in its best month to 757 in November 2026 [F]. The drop began before ChatGPT.
7. **Video can help you get noticed, but the evidence is thin.** One good experiment found that a personal video résumé raised callbacks by about 10 points. It did not test YouTube channels.

## 1. Evidence for the three tests

### Do people look for it?
| Topic | Evidence | Warning |
|---|---|---|
| Beginner Python (comparison) | About 3.68m sign-ups on [one Coursera course](https://www.coursera.org/learn/python) [F], `search` | A crowded topic, shown for scale |
| Power electronics, beginner | [139,680 sign-ups](https://www.coursera.org/learn/power-electronics) [F], `search` | Sign-ups are not finishers |
| Power electronics, advanced | [Converter control 31,481](https://www.coursera.org/learn/converter-control); [magnetics 16,378](https://www.coursera.org/learn/magnetics-for-power-electronic-converters-v2); [current-mode control 4,600](https://www.coursera.org/learn/current-modecontrol) [F], `search` | Courses opened at different times, so this is not a clean drop-out rate |
| Chip verification (testing a design before it is made) | Udemy students: [20,283](https://www.udemy.com/course/complete-systemverilog-for-rtl-verification-part-1/), [11,018](https://www.udemy.com/course/uvm-for-verification-part-1-fundamentals/), [8,025](https://www.udemy.com/course/design-verification-with-systemverilog-uvm/) [F], `search` | Udemy discounts heavily (background knowledge, not checked) |
| Electricity lessons in Spanish | 24% of one channel's views came from YouTube search, and 79% from people not subscribed [F] ([study by the channel's owners](https://pmc.ncbi.nlm.nih.gov/articles/PMC10861978/), data 2017-2022), `full` | One channel. Its owners wrote the study |
| Indian degree courses | 80,134 on Python for Data Science in the July-December 2026 list ([NPTEL](https://nptel.ac.in/courses?semester=jan2027)) [F], `search` | No figures found for power or chip courses |

All counts are from saved pages with unclear dates. **No useful demand number was found** for ships, insurance risk, lab biology, medical device rules, measurement science, compilers, GPU programming, quant maths or replication of papers. That is a gap in this research, not proof that nobody wants them.

### Is what exists poor, old or missing?
- **Grid protection is better served than expected.** Siemens has a [free video series](https://resources.sw.siemens.com/fi-FI/expert-tutorial-knowledge-for-relay-protection/). An [engineers' forum](https://eng-tips.com/threads/where-do-i-find-video-lecture-on-power-system-protection.373940) says a YouTube search finds dozens of good ones [F], `search`, date not seen.
- **Chip verification has many paid courses and fewer free ones** [E], `search`. Siemens' [free classroom material](https://blogs.sw.siemens.com/academic/free-classroom-resource-introduction-to-systemverilog) says it is not a verification course.
- **Quality is uneven.** In one check, 121 of 319 heart-development videos were rated useful ([study, 2024](https://doi.org/10.1002/ase.2467)) [F], `abstract`. No such audit was found for the engineering topics here.
- **Learners pick from the top of the list,** and that choice was not linked to how well they solved problems ([experiment, 2022](https://doi.org/10.1109/access.2022.3174368)) [F], `abstract`. So a better video can still go unseen.
- **University cuts.** India shut 454 mechanical and 409 civil engineering degree courses from 2012-13 to 2024-25 ([Careers360](https://news.careers360.com/engineering-btech-civil-mechanical-electrical-automobile-it-cse-ece-courses-shut-iit-admission-ai-ml-iti-polytechnic-curriculum), 2026) [F], `search`. Falling student interest is as likely a cause as lost supply.

### Did small or new channels do well?
This is the weakest part. No source gave clean results for small channels by engineering topic. Two warnings:
- On Udemy, other chip verification courses show only [159](https://www.udemy.com/course/systemveriloguvm-for-asicsoc-verification-part-1/), [40](https://www.udemy.com/course/system-verilog/) and [10](https://www.udemy.com/course/system-verilog-for-complete-beginners/) students [F], `search`. The same demand did not reach them. Their age was not seen.
- **Crowded does not mean closed.** Of newer Roblox channels, 42% had 1,000 subscribers after about a year, against 16% of other gaming channels ([vidIQ, 2026](https://vidiq.com/research/minecraft-roblox-small-creators/)) [F], seller's data, `search`. An empty topic may simply be one nobody watches.

### Languages and slow connections
| Language | Share of videos with a known language |
|---|---|
| English | about 32% |
| Hindi | about 10.5% |
| Spanish | about 8% |
| Arabic | just over 6% |

Source: [summary of TubeStats](https://collect.readwriterespond.com/%F0%9F%93%91-how-big-is-youtube/), a university dashboard built on random videos [E], `search`. An [earlier paper](https://journals.sagepub.com/doi/10.1177/20563051251363216) by the same team gives lower shares for the end of 2022 (English 20.1%, Hindi 7.6%, Spanish 6.2%), as it seems to count all videos.

- From background knowledge, not checked: Hindi and Spanish each have about 7% of the world's people as speakers. So **Hindi and Spanish are not short of video overall.** Engineering lessons could still be short. That was not measured anywhere I found.
- No video share was found for Urdu, Bengali or Indonesian.
- **Requests exist.** People have asked Khan Academy for [Urdu](https://support.khanacademy.org/hc/uz/community/posts/11321681651597/comments/11581334284941) and [Arabic](https://support.khanacademy.org/hc/vi/community/posts/115002432792/comments/360006905532) lessons [F], `search`. A few requests are not a market.
- **Automatic dubbing is a fast-moving rival.** It covers [27 languages](https://ppc.land/youtube-auto-dubbing-tops-6m-daily-viewers-expands-to-27-languages) with over 6 million daily viewers who watch ten minutes or more [F, YouTube's own figure, December 2025], `search`. Users [complain about its quality](https://heise.de/-10315551).
- **Slow connections.** 3.1 billion people live in mobile internet coverage but do not use it ([GSMA, 2026](https://www.gsma.com/newsroom/press-release/gsma-warns-of-emerging-global-ai-divide-as-three-billion-people-remain-offline-and-smartphone-component-costs-soar/)) [F], `search`. Coverage of the report blames phone prices most. That does not show demand for small-file lessons.

## 2. Base rates: how channels usually do
| Measure | Figure | Source |
|---|---|---|
| Videos above 1,000 views | 13% in a random sample. Another write-up implies 7% | [UMass team's blog, 2023](https://publicinfrastructure.org/2023/12/21/notes-from-random-youtube-coding/) [F], `search` |
| Same, other method | 11.6% above 1,000 views (late 2019) | [Pex](https://www.musicbusinessworldwide.com/88-4-of-videos-on-youtube-generate-fewer-than-1000-views/) [F], `search` |
| Middle video | 35-41 views, sources differ | Same sample, `search` |
| Channels reaching 1,000 / 10,000 / 100,000 subscribers | 40.6% / 7.9% / 1.3% of 61m channels with at least one visible subscriber | [vidIQ, July 2026](https://vidiq.com/research/youtube-subscriber-benchmarks-2026/) [F], `search` |
| Same, counting more channels | About 9% reach 1,000; about 0.28% reach 100,000 | Secondary site, `search`, weak |
| Under 1,000 subscribers, then a year later | 30.8% of those adding 52+ videos got there; 0.2% of those adding none | [vidIQ, Sept 2026](https://vidiq.com/research/youtube-uploads-1000-subscribers/) [F], `search` |
| One of the first ten long videos reaches 1,000 views in 30 days | 57.8% of channels that posted ten in 90 days | [vidIQ, July 2026](https://vidiq.com/research/youtube-first-10-videos-study/) [F], `search` |
| Advert income, channels under 10,000 subscribers | Typical channel: $88 in month one, $32 in month six (297 channels) | [AIR Media-Tech, 2026](https://air.io/en/air-data-findings/youtube-monetization-statistics-2026) [F], `search` |
| Advert income per 1,000 views, channels of 10,000-100,000 | $2.14 in the middle | Same source |
| Sponsors, education | $25-45 per 1,000 views | [Blog guide](https://fluxnote.io/guides/education-youtuber-income-breakdown-2026) [E], weak, `search` |

- At $2.14, a video with 10,000 views earns about $21 [E, my sum].
- vidIQ and AIR sell services to creators. Neither sample is random. Channels that post more also differ in skill and money, so posting more may not be the cause.
- French science video makers: a study of 622 channels with a survey of 180 makers found that many do not earn a living and spend their own money ([2021](https://doi.org/10.3389/fcomm.2021.612667)) [F], `abstract`.
- **Not found:** a trustworthy typical time to 1,000 subscribers, and real course sales per view.
- **Survivorship.** Every famous channel below is a survivor. Most channels that failed left no article to find.

## 3. Real cases
**The rule, written before any case was looked up:**
- *Group A:* the five winners each of the first and second Summer of Math Exposition (2021, 2022), picked by judges, not by views.
- *Group B:* at most six technical builders found through press coverage.
- *Group C:* at least eight educational channels or course providers that stopped, paused for over a year, closed, or said the money did not work.
- At least half must be failures, stalls or endings. Cases stay in even if nothing is found.

**Result:** 18 cases could be traced, and 11 of those are endings or failures. **The rule required at least half, so that share is not a finding.** Nine of the ten contest winners could not be traced after winning. No source gave any channel's **upload count before its first big success**. All sources are `search` unless marked.

| Case | What happened | What it suggests |
|---|---|---|
| **A. Spectral Collective** (maths) | One of [five 2022 winners](https://hexagon.renyi.hu/en/news/summer-math-exposition). Still running in 2025. A founder became a [guest maker on 3Blue1Brown](https://math.osu.edu/newsletter/autumn-2025/math-melts-and-freezes-ohio-state-alum-3blue1brown) | Judged work opened a door with the judge |
| **A. Nine other winners** ([2021](https://www.3blue1brown.com/blog/some1-results/), [2022](https://www.3blue1brown.com/blog/some2/)) | Later growth not found | Winning does not leave an easy public trail |
| **B. Ben Eater** (computer on breadboards) | [Worked at Khan Academy from 2011](https://eater.net/about). Sells kits. About 1.4m subscribers on one tracker | He had teaching experience and a product |
| **B. Sam Zeloof** (chips in a garage) | Made chips at home, showed them online, then [co-founded a chip firm with Jim Keller](https://techcrunch.com/2023/01/10/openai-in-talks-to-back-zeloof-and-chip-legend-kellers-startup-at-100-million-valuation) | No source says Keller found him through video |
| **B. Aaed Musa** (robots) | From a handful to [hundreds of thousands of subscribers](https://engineering.purdue.edu/ME/news/2026/aaed-musas-robots-launch-him-to-youtube-success) while a student. Graduated December 2025 | Full builds can grow. Later job not found |
| **B. Breaking Taps** (small-scale making) | [581,000 subscribers from 107 videos](https://vidiq.com/youtube-stats/channel/@breakingtaps/); only 1,000 gained in about four weeks to November 2026 | Few, strong videos; growth has slowed |
| **B. Applied Science** | [890,000 subscribers, 278 videos](https://vidiq.com/youtube-stats/channel/@appliedscience/about/index.md), October 2026 | Hard subjects can reach many |
| **B. The Hacksmith** | Joined in 2006. Full-time [about 2013](https://jawbreaker.transistor.fm/episodes/the-rise-of-the-creative-middle-class-lessons-from-the-hacksmith-and-colin-furze-on-youtube-success). In 2020 it paid over half a million dollars a year in wages, and [over half of income was sponsors](https://torontolife.com/life/internet-famous-how-james-hobson-a-k-a-the-hacksmith-brings-in-500000-a-year-building-superhero-props-on-youtube/) | About seven years first |
| **C. Every Frame a Painting** | Made [at a loss from April 2014 to December 2015](https://www.gwern.net/docs/www/medium.com/d83f54b2fe0ea2ceee5b58d7fb47189c4a6f4919.html). Ended 2017; the makers [were busy](https://www.tubefilter.com/2017/12/04/every-frame-a-painting-shut-down/). Returned seven years later around a film | Praise did not pay at first |
| **C. Vsauce2** | Ended in its old form in 2023. Maker said doing it "sustainably is impossible". Team then [hired by Popular Science](https://www.tubefilter.com/2024/03/06/popular-science-relaunch-youtube-channel-vsauce2-kevin-lieber-matthew-tabor/) | The channel failed as a business and worked as proof |
| **C. Tom Scott** | Stopped weekly videos in January 2024, tired. [Returned March 2026](https://www.tomscott.com/newsletter/2026-03-23) | A pause, not an end |
| **C. The Current Source** (electronics) | Quit in September 2019. [Forum users](https://eevblog.com/forum/other-blog-specific/the-current-source-quits-youtube/msg2718140) say he cited many hours that did not pay off | Second-hand |
| **C. Learn Electronics** | [Channel vanished](https://eevblog.com/forum/other-blog-specific/did-google-obliterate-another-channel-(www-youtube-comclearnelectronics)/msg5612571) days after an upload. Cause not known | Dependence on one platform |
| **C. Ben Heck Show** (electronics) | One company paid for it. [Host left in 2018](https://community.element14.com/challenges-projects/element14-presents/benheck/b/blog/posts/why-did-the-ben-heck-show-end-and-what-happened-to-the-ben-heck-show); the sponsor kept the audience under a new name | Whoever owns the channel keeps it |
| **C. Armchair Historian** | Announced in December 2025 that new videos would stop. He [denied that lost adverts were the reason](https://en.wikipedia.org/wiki/The_Armchair_Historian) | Cause unclear |
| **C. Khan Academy Arabic channel** | A user said it [had stopped two years before](https://support.khanacademy.org/hc/vi/community/posts/115002432792/comments/360006905532) | One user's claim, undated |
| **C. Josh Comeau** (web design courses) | New course heading for [about a third of usual launch sales](https://simonwillison.net/2026/Jul/3/josh-w-comeau/), July 2026. He thinks AI is the biggest reason | An audience did not protect sales |
| **C. Chegg** (homework answers) | [Cut 45% of staff](https://www.foxbusiness.com/technology/chegg-lay-off-45-workforce-ai-google-traffic-shifts-batter-business) in 2025; [sales down 48%](https://www.businesswire.com/news/home/20260506254680/en/) in Q1 2026 on a year before | Selling answers is the weakest place to be |
| **C. 2U, owner of edX** | [Bankruptcy in July 2024](https://www.timeshighereducation.com/news/online-course-provider-2u-files-bankruptcy) with about $945m of long-term debt. Kept operating | Sign-ups did not cover the debt |

**Outside the rule, so not counted.** I found these while searching for published channel data.
- **Sígueme la Corriente** (electricity, Spanish). It had 69,829 subscribers after 3 years and 7 months. Lessons made on request then averaged 72,934 views, against 26,337 for its curiosity videos. By the end of 2022 it had 146,772 subscribers from 147 videos ([owners' study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10861978/)) [F], `full`. The channel was already known, and remote teaching during Covid helped.
- **Scientific Animations Without Borders**, a US university group. It made over 470 videos, 70% not in English. It had about 10,400 subscribers after more than seven years, and most views came from the US ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8668831/), data to October 2018) [F], `full`. **The best counter-example to "just make it in local languages".** It also shared files by phone, which YouTube does not count.

## 4. What AI changed in 2025-2026
| Change | Evidence |
|---|---|
| Quick coding questions | Stack Overflow: 207,000 a month in March 2014, 109,000 in November 2022, 840 in October 2026 ([DataHub](https://datahub.io/blog/stack-overflow-collapse)) [F], `search` |
| Who left | Mostly newer users, on topics where ChatGPT does well. Reddit's developer groups did not shrink ([study to March 2023](https://doi.org/10.1038/s41598-024-61221-0)) [F], `abstract` |
| Google's AI answers | Cut search visits to English Wikipedia articles by about 5% ([October 2026](https://arxiv.org/abs/2602.18455)) [E], `abstract`. They appeared on 43% of US searches by mid-2026. One experiment found about 40% fewer clicks where they appear ([cited here](https://arxiv.org/abs/2611.37645)) [E], `abstract` |
| A free guide that sold a paid product | Tailwind says guide visits fell about 40% and income about 80%, while use of its tool grew ([January 2026](https://www.devclass.com/ai-ml/2026/01/08/tailwind-labs-lays-off-75-percent-of-its-engineers-thanks-to-brutal-impact-of-ai/4079571)) [F, founder's claim], `search` |
| Mass-made AI video | 104 of the first 500 Shorts shown to a new account (21%) were AI-made filler (Kapwing test, seen in press summaries such as [Tubefilter](https://tubefilter.com/2026/01/29/youtube-ai-slop-channel-crackdown-bans/)) [F], one account, from a firm that sells AI video tools, `search` |
| YouTube's answer | It renamed its rule "inauthentic content" in July 2025 and removed 16 big channels in January 2026 (same press coverage) [F]. In July 2026 it [wrongly blocked a Kurzgesagt video](https://kotaku.com/youtube-mistakenly-penalizes-popular-science-channel-kurzgesagt-for-ai-generated-slop-2000722702) [F], `search` |

**AI lessons are not simply worse.** In one test with 447 people, learners liked human-made videos slightly more but learned about the same ([2024](https://doi.org/10.1016/j.compedu.2024.105164)) [F], `abstract`. In another, students preferred AI videos made for them over human videos made for everyone ([2026](https://doi.org/10.1038/s41598-026-52798-9)) [F], `abstract`.

**What may last [G]:** things a chatbot cannot honestly have done. Real measurements, real failures, a visible machine, a named person who can be questioned. Against this: education channels showed no typical drop over two weeks in 2026 ([TubeAI](https://tubeai.app/blog/youtube-algorithm/why-are-my-youtube-views-dropping)), so video may be safer than text. That is a short window from a seller.

## 5. Does video work as proof of skill?
Levels follow `METHOD.md`: L1 someone claims it, L2 an employer or school says it uses it, L3 a named person got something and says why, L4 a study with a comparison group.

| Case | Level | Detail |
|---|---|---|
| Video résumé experiment, Québec | **L4** | Applications to 2,021 firms. Callbacks rose by more than 10 points (reported as 45% to 55.3%), and from 19.9% to 27.4% for applicants who showed a wheelchair ([IZA](https://newsroom.iza.org/en/archive/research/video-resumes-increase-callback-rates), [paper 2023](https://www.iza.org/publications/dp/13656)) [F], `search`. A private link, not a channel. The authors warn that the novelty may fade |
| Jacek Kubicki, home robots | L3 | Says one YouTube video led to a job at Hugging Face ([LinkedIn](https://lu.linkedin.com/in/jacekkubicki)), `search`. He had shared projects for about ten years, and says the video had about 350,000 views, which is far from typical |
| Vsauce2 team | L2 | Hired to run another channel. Proof of video skill, not of science skill |
| Breakthrough Junior Challenge | L2 | One winner a year, $400,000 in education awards shared with a teacher, over 2,500 applicants ([April 2026](https://breakthroughjuniorchallenge.org/news/51)) [F], `search`. School-age only |
| MIT maker portfolio | L2 for projects | Accepts project evidence. [No evidence found](https://www.collegetransitions.com/blog/do-i-need-a-maker-portfolio/) that a channel helps admission |
| Brian Douglas, Sam Zeloof | L1 | Good videos and good posts. No source says one caused the other |
| James Hobson | Against | His employer [refused to back his videos](https://www.asme.org/topics-resources/content/james-hobson-turns-fantasy-to-reality), so he resigned |

**No study was found on whether a YouTube channel raises the chance of a technical job, a university place or customers.** The video is better treated as a window onto checkable work than as the proof itself [G].

## 6. Ranked content gaps
**Live check, 2 January 2027.** 14 of 18 candidate topics have at least four search suggestions. Four do not, so they cannot be "unmet" under the fixed rules: ship officer oral exams, replicating papers, medical device submissions, and grid protection in Hindi. The rest of the YouTube test was not run (`tests/LIVE-CHECKS.md`).
**Yes** = evidence found. **Part** = mixed or indirect. **No** = evidence against. **?** = nothing found. Where the rival has no link, it is from background knowledge, not checked. Order is judgement [G].

| # | Gap | 1. Looked for | 2. Weak supply | 3. Small channels won | Verdict | Main rival | How this could be wrong |
|---|---|---|---|---|---|---|---|
| 1 | Worked electricity and machines problems in Spanish | Yes | ? | Part | **Unproven, closest** | Sígueme la Corriente itself | One channel, Covid years, already 70,000 subscribers |
| 2 | Power electronics with measured results and failures | Yes | Part | ? | **Unproven** | [Coursera, Colorado](https://www.coursera.org/specializations/power-electronics) | Interest may stop at beginner level |
| 3 | A free, complete chip verification project | Yes | Part | No | **Unproven** | Udemy series; Siemens | Most buyers may need a job reference, not a lesson |
| 4 | Full robot and hardware builds, mistakes included | Yes | ? | Part | **Popular** | Large maker channels | Viewers may want fun, not lessons |
| 5 | Finding faults on real factory machines | Part | ? | ? | **Unproven** | [RealPars](https://sponsorradar.com/channels/realpars) (546,000 or 1.2m subscribers; trackers differ) | Needs access to machines |
| 6 | Tuning a controller on a real motor | Part | No | Part (old) | **Popular** | [MathWorks with Brian Douglas](https://www.mathworks.com/videos/series/control-systems-in-practice.html) | Real hardware may still be missing |
| 7 | Grid protection settings, worked through | ? | No | ? | **Unproven, weaker than expected** | Siemens' free series | Maker videos may be too tied to products |
| 8 | Ship officer oral exam practice | ? | ? | Part | **Unproven** | [Casual Navigation](https://casualnavigation.com) | Few people; rules differ by country |
| 9 | Engineering lessons in Hindi, Urdu, Bengali or Arabic | Part | Part | No | **Unproven** | [NPTEL](https://nptel.ac.in/translation), automatic dubbing | Learners may want English for jobs |
| 10 | Lab methods: why it failed and how to fix it | ? | ? | ? | **Unproven** | JoVE, kit makers | Labs teach this in person |
| 11 | Medical device paperwork, one full example | ? | ? | ? | **Unproven** | [UC Santa Cruz course](https://www.coursera.org/learn/communicating-and-negotiating-with-fda-medical-devices); consultants | Firms pay advisers instead |
| 12 | Re-running papers and honest error bars | ? | ? | ? | **Unproven** | Blogs, university courses | May be admired and not watched |
| 13 | GPU and compiler work, measured step by step | ? | ? | ? | **Unproven** | Chip makers' guides; chatbots | AI help is strongest in code [G] |
| 14 | Insurance pricing and catastrophe models | ? | ? | ? | **Unproven** | Actuarial exam providers | Tiny audience |
| - | Beginner Python (comparison) | Yes | No | ? | **Popular** | Everyone | - |

Career-reality videos, sponsor-free comparisons and low-data lessons were on the list to check. No usable demand evidence was found for any of them.

## 7. A cheap test for any one of them
**Cost:** $0 and 20 hours. Keep inside whatever weekly limit your own plan sets.

1. **Hours 1-3.** Run `tests/YOUTUBE-RULES.md` on your topic by hand. Watch the top five videos. Write down one question they all fail to answer. If you cannot find one, stop.
2. **Hours 4-16.** Make four plain videos of 5-12 minutes. Two on the gap, two on a popular neighbouring topic, with the same effort. Each solves one problem. At least one shows a real measurement or a real failure.
   These are rough test clips of about 3 hours each. A polished explainer takes 60-150 hours.
3. **Hours 17-20.** Post one a week, taking gap and popular topics in turn. Share each once, in one place where such questions are asked, if its rules allow.
4. **Judge each video on its own first 30 days.** Two against two can flip by luck, so treat the result as a hint.

**Carry on only if all three hold:**
- the two gap videos together get more views from YouTube search than the two popular-topic videos;
- at least three strangers ask a specific follow-up question or say they used it;
- at least one working person in the field says it is correct.

**Stop otherwise.** Also stop if the four videos are not out by hour 20. Do not use 1,000 views as the test: over half of channels that post ten long videos get that once (section 2).

**Limit:** four videos can show that a topic is alive. They cannot prove it is dead.

## 8. Gaps and failures of this research
- **YouTube was never opened.** Test 3 rests on news, trackers and two owner-written studies.
- **A public data set of channel histories** ([TubeCensus, 2026](https://arxiv.org/abs/2605.06999), paper `full`) could show how small channels grow. The download was blocked by this session's automatic permission check, so it was not used.
- **Nine contest winners were not traced.** They are the fairest sample here, so this is the biggest hole in section 3.
- Most facts are `search`. Exam-prep demand for ships, course sign-ups for medical device rules, and poor-quality rates for trade videos were searched for without result.
- Library and book data, and questions per month on the smaller Stack Exchange sites, were not found or not reached.
- This was written by an AI system. Claims that AI replaces teaching deserve extra doubt from that source.

## 9. Candidate predictions
| Claim | Chance | Settles | Source | Wrong if |
|---|---|---|---|---|
| **Withdrawn after the attack** (already true in November 2026): Stack Overflow gets fewer than 840 new questions in October 2027 | - | November 2027 | Stack Exchange public data, same count as DataHub | 840 or more |
| **Withdrawn after the attack** (in practice already decided by the company's guidance): Chegg's Q1 2027 sales are below $63.3m | - | May 2027 | Company results | $63.3m or more. Void if sold or not reported |
| If the YouTube test is run as written, five or fewer of the 18 candidates score "unmet" | 75% [G] (was 85%) | When run, by 31 December 2027 | `tests/YOUTUBE-RULES.md` | Six or more. Void if the test is thrown out by its own rules |
