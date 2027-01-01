# Batch 2: How top people learned scarce skills

Written 2027-01-01. Labels [F]/[E]/[G] and marks `full`/`abstract`/`search` follow `METHOD.md`.

## Short version

1. **The best-supported pattern is long work whose results were scored or used by other people.** But the lists I drew from are prizes and rankings, so public, judged work is partly built in. Many people who never rise do the same.
2. **Formal training was common, but the lists decide much of this.** All nine people from career awards (chips, power, finance) hold doctorates, and such awards favour professors. Among the other 20 places it was 6. Security looked different: no degree was reported for any of the four. [F, mostly `search`]
3. **Early starts are common in contests, not everywhere.** Contest programmers began as children or teenagers. One quantitative finance winner entered the field near age 30. One security millionaire started after selling computers.
4. **Hours are needed but do not separate the best from the rest.** In chess, 4 of 31 intermediate players had practised more than the average master. [F, `search`] The slowest player to reach master needed 8 times the practice of the fastest ([2007 study](https://doi.org/10.1037/0012-1649.43.1.159); `abstract`).
5. **Helpers and head starts show up in most of the detailed stories:** programmer parents, a parent's colleague who coached, a brother already in the trade, a PhD adviser.
6. **The best evidence for how to study does not come from famous people.** It comes from experiments: test yourself, space it out, study worked examples first, then solve alone. Copying answers from AI raised scores during practice and lowered them afterwards in several trials, though a pooled study of 10 programming courses found no clear loss.
7. **No trait here has been shown to cause success.** Only winners were sampled. Nearly everything they share is also common among people who stopped.

## Sampling frame (written before any life story was read)

People are picked by rule from a list that an outsider keeps. Nobody is added because they have a good story. Nobody is dropped because nothing was found.

| # | Field | Outside list | Rule |
|---|---|---|---|
| 1 | Competitive programming | Codeforces, highest rating ever reached | Top 3 in the newest copy of that list I can find |
| 2 | Applied machine learning | Kaggle competitions ranking | The 3 most recent different people I can confirm as world number 1 |
| 3 | AI systems and compilers | (a) PyTorch Foundation hosted projects; (b) ACM Software System Award for a compiler still in use | (a) First author of the main paper for PyTorch, vLLM and DeepSpeed; (b) first named winner for LLVM |
| 4 | Chip design | IEEE Donald O. Pederson Award in Solid-State Circuits | The 3 newest winners (first named if shared) |
| 5 | Security | HackerOne, first people to earn $1 million in bug rewards | The first 4 in order |
| 6 | Forecasting | Annual Astral Codex Ten (ACX) contest | First place in the 3 newest finished contests |
| 7 | Quantitative finance | IAQF Financial Engineer of the Year | The 3 newest winners |
| 8 | Power engineering | IEEE Medal in Power Engineering | The 3 newest winners (first named if shared) |
| 9 | Technical teaching online | JPBM Communications Award (mathematics societies) | The 3 newest winners known mainly for online video or web work |

That is 28 places. Robotics was left out to keep the number workable; that is a gap, not a finding.

Names the rules produced (fixed before reading stories): 1 tourist, jiangly, Benq. 2 Christof Henkel, Guanshuo Xu, Philipp Singer. 3 Adam Paszke, Woosuk Kwon, Jeff Rasley, Chris Lattner. 4 Jan Rabaey (2026), Michiel Steyaert (2025), Deog-Kyoon Jeong (2024). 5 Santiago Lopez, Mark Litchfield, Nathaniel Wakelam, Frans Rosen. 6 Peter Wildeford (2025), 2024 winner, 2023 winner. 7 Bruno Dupire (2025), Robert Whaley (2024), Leif Andersen (2023). 8 Fang Zheng Peng (2026), Johann Kolar (2025), Deepak Divan (2024). 9 Grant Sanderson (2023), Vi Hart (2018), Matt Parker (2018).

**Two corrections after the frame was fixed.** The rules give 29 places, not 28; I had added wrongly. Two picks needed a judgement: no dated list of Kaggle number ones could be opened, so the three are confirmed former number ones, *not proven to be the newest three*; and the 2023 ACX contest was re-scored, so the name below is the re-scored winner of its "full" round. The original first place is described only as obscure.

**What the lists favour.** The chip, power and finance awards go to people late in long careers. They will over-represent professors and under-represent engineers inside companies. Rankings favour people who stay for years.

## What was found

Almost every entry comes from a search summary of the linked page (`search`), because the pages could not be opened. "Not found" means my searches showed nothing. It does not mean the thing did not happen. Only professional facts are given.

| Person (place on list) | Start | Formal training | Helper or community | Head start reported | First public work, and what got them noticed |
|---|---|---|---|---|---|
| **Gennady Korotkevich**, "tourist" ([1](https://en.wikipedia.org/wiki/Gennady_Korotkevich), [2](https://www.redgreencode.com/cpfaq-how-did-x-become-a-top-competitive-programmer-part-2/)) | About 6-8 | Computer science, ITMO University | Mikhail Dolinsky, a noted teacher and colleague of a parent, lent a book | Both parents are university programmers | International contests from about age 11. Early on, trained up to half a day |
| **jiangly**, Lingyu Jiang ([profile](https://iq.opengenus.org/lingyu-jiang)) | 11 | Peking University | Not found | Not found | Local contests, then world finals. Own account: not found |
| **Benjamin Qi**, "Benq" ([Olympiad interview](https://ioinformatics.org/interview/interview-benjamin-qi/27), [profile](https://en.everybodywiki.com/Benjamin_Qi)) | First US contest December 2015 | MIT | Codeforces; later led a free study guide | Not found | Olympiad winner 2018 and 2019 |
| **Christof Henkel** ([NVIDIA](https://blogs.nvidia.com/blog/2023/10/23/nvidia-life-kaggle-ai-contest-sign-language-recognition), [own post](https://x.com/kagglingdieter/status/1916855045825696161)) | After doctorate | PhD, mathematics | Kaggle | Strong maths | Contest results; now on NVIDIA's Kaggle team |
| **Guanshuo Xu** ([H2O.ai](https://www.h2o.ai/blog/what-it-takes-to-become-a-world-no-1-on-kaggle/)) | During or after PhD | PhD, electrical engineering | Kaggle, colleagues | PhD topic matched a contest later won | Contest results; worked at H2O.ai |
| **Philipp Singer** ([H2O.ai](https://www.h2o.ai/blog/meet-the-data-scientist-who-just-cant-stop-winning-on-kaggle/)) | After PhD | PhD, computer science | Teammate Dmitry Gordeev | Research training | Contest results; worked at H2O.ai |
| **Adam Paszke**, PyTorch ([The New Stack](https://thenewstack.io/official-pytorch-documentary-revisits-its-past-and-its-future/), [interview](https://hub.baai.ac.cn/view/29924)) | First-year student when noticed | Computer science and maths, Warsaw | Torch users; Soumith Chintala | Not found | Blog posts explaining how Torch worked inside, then a message asking for an internship |
| **Woosuk Kwon**, vLLM ([talk bio](https://raysummit23.anyscale.com/agenda/sessions/338), [podcast](https://pod.wave.co/podcast/ai-a16z-bb478300-96d5-4003-8143-050e1d6397e5/inferact-building-the-infrastructure-that-runs-modern-ai)) | Not found | PhD, Berkeley. Sources conflict on the first degree | Adviser Ion Stoica and his lab | A top lab with a live problem | A side project to speed up a slow lab demo, released as open code |
| **Jeff Rasley**, DeepSpeed ([bio](https://snowflake.com/en/blog/authors/jeff-rasley/)) | Not found | PhD, Brown | Microsoft team | Not found | Open-source library |
| **Chris Lattner**, LLVM ([interview](https://podscripts.co/podcasts/lex-fridman-podcast/chris-lattner-compilers-llvm-swift-tpu-and-ml-accelerators), [profile](https://en.wikipedia.org/wiki/Chris_Lattner)) | "As a kid" | PhD, Illinois | Adviser Vikram Adve | Parents bought a programming book | LLVM, begun in 2000 as a student. Apple hired them in 2005 to finish it for products |
| **Jan Rabaey** ([bio](https://www.janrabaey.com/about)) | Not found | PhD, KU Leuven | Berkeley, imec | Not found | Research, textbook |
| **Michiel Steyaert** ([KU Leuven](https://micas.esat.kuleuven.be/team/michiel-steyaert)) | Not found | PhD, KU Leuven | MICAS lab | Not found | Best-paper award 1990 |
| **Deog-Kyoon Jeong** ([prize page](https://www.hoamfoundation.org/eng/foundation/popup/pop_02.asp)) | Not found | PhD, Berkeley | Not found | Not found | Not found |
| **Santiago Lopez** ([HackerOne](https://www.hackerone.com/blog/trytohack-makes-history-first-bug-bounty-hacker-earn-over-1-million)) | 16 | None reported | Blogs and YouTube | Not found | First reward $50, a year later. 6-7 hours a day |
| **Mark Litchfield** ([HackerOne](https://www.hackerone.com/blog/hacker-hall-fame-blog-mark-litchfield-mlitchfield), [Mirror](https://www.inkl.com/news/schoolboy-who-failed-a-level-computing-becomes-one-of-world-s-richest-hackers)) | 1999, already working | Failed A-level computing; a Windows server course | Brother already in security | Family link; they ran a security firm | Security work first; Yahoo's rewards later drew them in |
| **Nathaniel Wakelam** ([HackerOne](https://www.hackerone.com/blog/hacker-hall-fame-blog-nathaniel-wakelam-nnwakelam), [bio](https://www.bigmarker.com/series/702a3efa26e8/show_speaker_details)) | First bug as a teenager; first HackerOne report at 21 | Not found | A friend showed them the work | Not found | Public bug reports |
| **Frans Rosén** ([Breaker](https://breakermag.com/a-bug-bounty-hunter-tells-all/), [Bloomberg](https://www.bloomberg.com/news/articles/2015-03-12/ethical-hackers-booming-job-market)) | Bug hunting from 2012 | Not found | Security start-up Detectify | Already a web developer | Public reports and technical posts |
| **Peter Wildeford** ([own post](https://x.com/peterwildeford/status/2018769701241769990)) | Not found | Not found | Metaculus | Not found | Placed 20th, 12th, 12th, then 1st in four contests |
| **2024 ACX winner** | **Not found** | - | - | - | Searched twice; no name appeared |
| **Ezra Karger** (2023, re-scored; [CV](https://www.chicagofed.org/-/media/others/people/cv/cv-karger.pdf?sc_lang=en), [re-scoring](https://www.astralcodexten.com/p/open-thread-320)) | Superforecaster in 2015 | Economist; degree not checked | Good Judgment Project | Professional economist | Forecast scores |
| **Bruno Dupire** ([own account](https://cfm.com/cfm-talks-to-dr-bruno-dupire/), [profile](https://oreilly.com/library/view/derivatives-models-on/9780470013229/33_c07b.html)) | Entered finance near 30 | Master's in AI, PhD in numerical analysis | Researcher Francisco Varela | Early AI training | Sold a neural-network study of currency rates in 1987 |
| **Robert Whaley** ([bio](https://business.vanderbilt.edu/bio/robert-whaley)) | Not found | PhD, Toronto | Not found | Not found | Options research |
| **Leif Andersen** ([NYU](https://math-finance.cims.nyu.edu/team/leif-andersen/), [GARP](https://www.garp.org/risk-intelligence/technology/financial-engineer-year-240216)) | Entered finance 1993 | MBA, PhD in finance | General Re team | Was a robotics engineer | Published models |
| **Fang Zheng Peng** ([Pitt](https://engineering.pitt.edu/people/faculty/fang-peng/)) | Not found | PhD, Nagaoka | Industry, then a national laboratory | Not found | Z-source paper, 2003 |
| **Johann Kolar** ([IEEE](https://iten.ieee-ies.org/announcement/2025/johann-walter-kolar-receives-the-ieee-medal-in-power-engineering/)) | Not found | PhD, Vienna | Not found | Not found | Vienna Rectifier, 1993 |
| **Deepak Divan** ([Georgia Tech](https://www.ece.gatech.edu/faculty-staff-directory/deepakraj-m-divan)) | Not found | IIT Kanpur; PhD, Calgary | Wisconsin-Madison | Not found | Research, then several companies |
| **Grant Sanderson** ([FAQ](https://www.3blue1brown.com/faq/), [profile](https://en.wikipedia.org/wiki/3Blue1Brown)) | Videos in 2015 | Maths degree, Stanford | Khan Academy talent search | Top university | Own animation code; channel first a way to practise coding |
| **Vi Hart** ([profile](https://en.wikipedia.org/wiki/Vi_Hart)) | Geometry conference at 13 | Music degree | Father | Father is a computer science professor and mathematical sculptor | One doodling video spread in November 2010 |
| **Matt Parker** ([LeftLion](https://leftlion.co.uk/legacy-content/scibar-stand-up-maths-mathematician-matt-parker-8097/), [Comedy Guide](https://comedy.co.uk/live/fgwg/matt_parker)) | Stand-up in 2009 | Physics and maths | Evening comedy course; Numberphile | Taught maths for a living | Evening gigs while still teaching |

### In their own words

- **Henkel:** the grandmaster title "took me 4,000 hours", and "over 10,000 hours to eventually reach #1 overall." Climbing meant "ideas failing, and constant iteration" ([post](https://x.com/kagglingdieter/status/1916855051865251919), April 2025; `search`). This was after a maths doctorate.
- **Qi:** on the free US training pages: "worked through most of them during the summer" ([interview](https://ioinformatics.org/interview/interview-benjamin-qi/27); `search`).
- **Lattner:** "I think I started as a kid and my parents got a basic programming book" ([transcript](https://podscripts.co/podcasts/lex-fridman-podcast/chris-lattner-compilers-llvm-swift-tpu-and-ml-accelerators), 2019; `search`).
- **Sanderson:** "the things that I've learned best" are "the ones that have some element of rediscovery" ([transcript](https://karpathy.ai/lexicap/0118-large.html), 2020; `search`).

Only Henkel gave a career total of hours. So this sample cannot say how many hours are typical.

## What they share, and whether that means anything

Counts are lower limits [E], from the table above.

| Pattern | In this sample | Also common among people who did not rise? |
|---|---|---|
| Work that outsiders could score, use or read | 28 of 28 named, **but the lists require it** | **Yes.** 197,561 people entered 214 medal-eligible Kaggle contests ([arXiv 2608.17111](https://arxiv.org/abs/2608.17111), 2026; `full`) |
| Years in one area | Nearly all whose dates are known | **Yes.** See plateaus below |
| University-level training | At least 22 | Yes. 66% of surveyed developers hold a bachelor's or master's degree ([Stack Overflow](https://survey.stackoverflow.co/2024/developer-profile/), 2024; `search`) |
| Doctorate | 15 | Yes: most doctorate holders win no such award |
| Helper | 9 name a person; about 8 more a lab, team or employer | Probably; no comparison data found |
| Head start from family, training or an earlier job | About 14, loosely defined | Unknown. Childhood exposure does matter on average (below) |
| Began before 18 | 7 found | Yes. Most young prodigies do not become top adults |
| Entirely self-taught | 1 clear case (Lopez) | Yes; the count of self-taught people who failed is not recorded |

**Nearly all:** long effort plus judged public work. **Only common:** a doctorate, a named helper, an early start. **Not shared:** age at start, degree subject, or one method of learning.

**How work got noticed** fell into four types. A score on a ranking (programming, Kaggle, forecasting). A reward paid by a company (security). Something other people used (PyTorch, vLLM, LLVM, converters). An explanation others passed on (Paszke's posts, Hart's video).

## Testing the patterns against research

| Claim | What research found | Verdict |
|---|---|---|
| Practice makes the difference | Practice explained 24% of differences in games, 23% in music, 20% in sport, 5% in education and 1% in professions ([Macnamara 2014](https://doi.org/10.1177/0956797614535810), corrected by the authors in 2018; [corrected values](https://pmc.ncbi.nlm.nih.gov/articles/PMC7461852), `full` passage). Among elite athletes: 1% ([2016](https://doi.org/10.1177/1745691616635591); `abstract`) | Needed, far from enough |
| The "10,000 hours" rule | A repeat of the famous violin study found the best players averaged 8,224 hours alone by 18, and the merely good averaged 9,844, a gap within chance. **Both had about twice the hours of the weakest group (4,558).** Hours separate the serious from the rest, not the best from the good. Ranges ran from 3,978 to 14,664 among the best ([2019](https://doi.org/10.1098/rsos.190327); `full`). Chess mastery may need at least 3,000 ([Campitelli and Gobet 2011](https://doi.org/10.1177/0963721411421922); `abstract`) | **False as a rule** |
| Start early and specialise | World-class adult athletes specialised *later* than national-class ones ([2021](https://doi.org/10.1177/1745691620974772); `abstract`). A 2025 review says the same for science, music and chess ([Science](https://doi.org/10.1126/science.adt7790); `abstract`) | **Disputed.** See below |
| Programming talent is about maths | In 36 adults, reasoning and memory explained 34% of differences in learning Python, language skill 17%, number skill 2% ([2020](https://doi.org/10.1038/s41598-020-60661-8); `abstract`) | Interesting; very small study |
| Young talent shows | Maths Olympiad performance predicts later research. Entrants from low-income countries wrote 34% fewer papers and got 56% fewer citations than equally talented peers ([Agarwal and Gaule 2020](https://doi.org/10.1257/aeri.20190457); `abstract`) | Talent is real, and so is place |
| Olympiad medallists do well | Of 2,785 medallists from 1986-2005, about half ended up abroad. Over three quarters of their non-academic jobs were in software or finance ([2024](https://doi.org/10.1007/s11192-024-05042-y); `abstract`) | Strong paths, but for a tiny selected group |
| Contest winners are worse at work | Peter Norvig said in 2015 that contest success went with *lower* job performance at Google. A later comment under their name says it held in a small early data set and **"went away"** with more data ([archived comment](https://gwern.net/doc/www/news.ycombinator.com/0da183095c0ce94fdfb141e1f4ebb3fc770847a2.html); `search`, wording as summarised) | **Do not repeat the original claim** |
| Contest rating predicts careers | A paper reports 88.8% accuracy at sorting 625 users by job readiness ([arXiv 2508.00772](https://arxiv.org/abs/2508.00772); `full`). It clearly shows no actual hiring outcome | Not evidence of hiring |
| Mentors matter | Students of future prize-winning scientists were 2-4 times as likely to reach the top as matched peers ([2020](https://doi.org/10.1073/pnas.1915516117); `abstract`). Not random: good students may pick good mentors | Likely helps; size uncertain |
| Exposure matters | Children from the richest 1% of families were 10 times as likely to become inventors as those from below-median homes. Moving to an inventive area young raised the odds ([2018](https://doi.org/10.1093/qje/qjy028); `abstract`) | Good evidence |
| Developers are self-taught | 82% had used online resources and 49% had learned at school ([2024 survey](https://survey.stackoverflow.co/2024/developer-profile/); `search`). People ticked several boxes | Most mix both. It is not a count of self-taught people |
| Bootcamps work | One programme raised earnings and technical employment, mainly through its **apprenticeship** part ([LaunchCode](https://doi.org/10.3102/01623737231199985); `abstract`) | Modest; paid practice seems to do the work |

**The late-specialising dispute.** The 2025 review says young stars and adult stars are nearly 90% different people. Critics answer that this is partly a selection effect, because looking only at the top can create a false trade-off. They also say early success still raises the odds of later success ([comment](https://zenodo.org/records/18007684); [statistics blog](https://statmodeling.stat.columbia.edu/2026/05/13/recent-discoveries-on-the-persistence-of-statistical-fallacies/); both `search`). In chess, about 1 in 4 players who were serious before 13 reached international level, against 1 in 55 who began later ([Gobet and Campitelli 2007](https://doi.org/10.1037/0012-1649.43.1.159), figures as quoted in later papers; `search`). Keen children may start earlier, so that is not proof either. My reading [G]: a late start is not fatal in engineering or finance, and is a real handicap in chess-like contests.

### How to study: the strongest evidence

| Method | Result |
|---|---|
| Test yourself instead of rereading | Medium gain in 222 classroom studies with 48,478 students, 0.50 of a standard deviation ([2021](https://doi.org/10.1037/bul0000309); `abstract`) |
| Spread practice out | Supported by 317 experiments, mostly on memory for words ([2006](https://doi.org/10.1037/0033-2909.132.3.354); `abstract`) |
| Study solved examples first | Gain of 0.48 of a standard deviation in maths ([2023](https://doi.org/10.1007/s10648-023-09745-1); `search`) |
| Solve problems instead of listening | Exam scores up 0.47 of a standard deviation in science courses ([2014](https://doi.org/10.1073/pnas.1319030111); `abstract`). Students *felt* they learned less ([2019](https://doi.org/10.1073/pnas.1821936116); `abstract`) |
| Short training with scored feedback | Under an hour of training improved forecasting accuracy 6-11% ([2016](https://doi.org/10.1017/S1930297500004599); `abstract`) |

**AI help is mixed, and how it is used matters.**
- High-school maths: students with a plain chatbot scored 17% lower once it was removed. A version that gave hints did no harm, but no measurable good either ([Bastani 2025](https://doi.org/10.1073/pnas.2422633122); `full`, selected passages).
- Programmers learning a new library: about 15% lower on the quiz and no clear time saved (52 people; [arXiv 2601.20245](https://arxiv.org/abs/2601.20245), 2026; `full`, selected passages). People who asked for explanations scored 65-86%. Those who handed over the work scored 24-39%. Those groups are tiny and were not assigned at random.
- First-year programming: in a trial with 275 students, AI improved scores on the task but not learning ([TUM](https://portal.fis.tum.de/en/publications/less-stress-better-scores-same-learning-the-dissociation-of-perfo/), June 2026; `search`).
- **Neither harm nor gain shown:** a review pooled 10 programming studies. When AI was banned in the exam, AI-taught students did about the same (-0.06 of a standard deviation, range -0.36 to +0.24). When AI was allowed in the exam they scored much higher (+0.76). That shows help from the tool, not learning ([arXiv 2605.04779](https://arxiv.org/abs/2605.04779), May 2026; `full`, selected passages).

**Is "learning by building" proven?** Not by this batch. Many people here learned on real projects, but so do most ordinary engineers. I found no trial of self-chosen projects. Solved examples first, then unaided problems, has better support for beginners.

## Failures and base rates

| Route | How many fall short |
|---|---|
| Codeforces | Among active users in 2024, 1900 points meant the top 6% and 2400 the top 0.8%. Median: 1143 ([user analysis](https://codeforces.com/blog/_bidhayak); `search`). People who quit are left out, so the real odds are worse |
| Codeforces plateaus | Users report 550 problems solved and still on the lowest title, and 650 solved over two years without the next one ([post](https://codeforces.com/blog/entry/98901) and nearby results; `search`; anecdotes) |
| Chess | 4 of 31 intermediates had practised more than the *average master*; masters' average was 10,530 hours ([quoted table](https://www.econlib.org/archives/2014/07/your_big_doubts.html); `search`) |
| Kaggle | 387 competition grandmasters (April 2026; other counts run from 362 to 612) against 197,561 entrants in the paper above: about 0.2% [E], from two different dates. Of earlier entrants with no medal, **7.8%** were still entering in the AI period; with 6 or more medals, 56.6% ([arXiv 2608.17111](https://arxiv.org/abs/2608.17111); `full`) |
| Bug hunting | About 12% of HackerOne hackers earned $20,000 or more a year ([2019 report](https://portswigger.net/daily-swig/bug-bounty-earnings-soar-but-63-of-ethical-hackers-have-withheld-security-flaws-study); `search`; old, company data). Curl ended its reward programme in 2026 ([Dark Reading](https://darkreading.com/vulnerabilities-threats/vulnpocalypse-repricing-bug-bounty-economy); `search`) |
| PhD | In the US, 64% of engineering and 55% of maths and physical science students finished within ten years ([report](https://apps.dtic.mil/sti/trecms/pdf/AD1121637.pdf); `search`). **Students from the 1990s; nothing newer found** |
| Free online courses | 3.13% of participants finished in 2017-18; 52% of those who registered never opened the course ([2019 study](https://webs.um.es/jruiperez/papers/journals/2019_Science_MOOCPivot_postprint.pdf); `search`; old) |
| School 42, Paris | 64,000 tested, over 20,000 passed, 3,000 admitted ([WEF](https://www.weforum.org/stories/education-and-skills/welcome-to-ecole-42-the-teacher-less-coding-school-in-paris/); `search`; before 2020). Independent drop-out figures: not found |
| Recurse Center | No outcome study found |

**Survivor bias in one line:** the Kaggle number one and the person with no medal may both say "I kept trying". Only one gets interviewed.

## What a learner can copy, and cannot

| | Evidence | Why |
|---|---|---|
| **Can copy** | | |
| Test yourself and space it out | **Strong** | Many experiments, though mostly school tasks |
| Study solved examples, then solve alone | **Strong** in maths; less sure elsewhere | Pooled experiments |
| Get scored by someone else, often | **Moderate** | Forecasting trials; common in this sample, but built into the lists |
| Use AI for hints and explanations, not finished answers | **Moderate**, mixed | Trials disagree on size |
| Seek paid practice or an apprenticeship | **Moderate** | One careful programme study |
| Find a teacher, team or community | **Moderate** | Large matched study, not random |
| Work on something people use, and explain it publicly | **Weak** | Several cases here; no comparison group |
| Combine two fields (engineering then finance, teaching then comedy) | **Weak to moderate** | Cases here; the wider research is disputed |
| Keep going for years | **Weak as advice** | Needed, but many who do it level off. Check your score, not your hours |
| **Cannot copy** | | |
| Programmer or professor parents | Good evidence that exposure matters | Free communities replace part of it |
| Starting at age 6-11 | Mixed | Matters most in contests, least in engineering |
| Reasoning ability | Moderate | Predicts speed of learning |
| Good timing (first years of Kaggle, bug rewards or PyTorch) | Weak, but plausible [G] | Fewer rivals then than now |
| A leading lab and adviser | Moderate | You can apply, but places are few |

## Gaps

- Most life stories rest on search summaries of interviews. I could not open the interviews.
- No learning story was found for Jeong, Steyaert, Whaley, Kolar or Rasley beyond degrees and posts. One winner has no name here.
- Robotics was not sampled. Engineers who work in secret, such as traders and chip designers inside companies, are missing.
- There is no matched group of people who did the same things and failed. This is the largest weakness.
- Not found: a true study following new Codeforces users over time; recent PhD completion; any trial of self-chosen projects.

## Candidate predictions

| Claim | Chance | Settles | Source | Wrong if |
|---|---|---|---|---|
| Nobody except tourist and jiangly reaches 4000 on Codeforces | 80% [G] | 31 December 2027 | Codeforces profiles; check who has already reached it before scoring | A third account reaches it, or already had (profiles could not be opened). Ratings have been falling since 2025 in one user analysis |
| The journal *Science* publishes a formal critique of the 2025 late-specialising review, or a correction to it | 35% [G] | 31 December 2027 | science.org page for the review | Nothing is published there |
| **Withdrawn after the attack** (the 2026 survey is already out): the next Stack Overflow survey shows more than 44% using AI tools to learn to code | - | 31 December 2027 | Survey page | 44% or less. Void if not asked. I have not seen the 2026 figure, so it must be checked first |
