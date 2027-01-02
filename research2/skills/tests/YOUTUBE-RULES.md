# YouTube test: rules fixed before any look at YouTube

Written 2027-01-01 by the batch 5 agent. No YouTube page had been opened when this was written. Changes after this point go in a dated "Changes" section at the end, never in the text above it.

## What it tests
Does a topic meet all three parts of "unmet demand" in `METHOD.md`? (1) People look for it. (2) What exists is poor, old or missing. (3) Small channels on it did well.

It measures **views and search results**. It does not measure whether people learn, pay, or get hired.

## The 24 topics
Two fixed searches each. Type them exactly, without quote marks. A = the plain topic. B = a real problem a learner would have. "Stem" is what is typed to collect search suggestions.

### 18 candidates
| # | Topic | AI? | Search A | Search B | Stem |
|---|---|---|---|---|---|
| 1 | Chip verification | AI-linked | uvm testbench tutorial | uvm verification project from scratch | uvm |
| 2 | Chip timing and layout | AI-linked | static timing analysis tutorial | openroad rtl to gds full project | static timing analysis |
| 3 | GPU programming | AI | cuda programming tutorial | cuda kernel optimization profiling example | cuda programming |
| 4 | Compilers | AI-linked | mlir tutorial | write an llvm compiler pass step by step | mlir |
| 5 | Honest statistics for AI tests | AI | llm evaluation tutorial | llm benchmark confidence intervals | llm evaluation |
| 6 | Quant maths | No | stochastic calculus for finance | stochastic calculus solved problems | stochastic calculus |
| 7 | Grid protection | No | power system protection tutorial | distance relay setting calculation example | distance relay |
| 8 | Power electronics | No | flyback converter design | flyback transformer design measured results | flyback converter |
| 9 | Control on a real machine | No | field oriented control tutorial | motor current loop tuning oscilloscope | field oriented control |
| 10 | Radio frequency | No | vna measurement tutorial | antenna matching network nanovna step by step | nanovna |
| 11 | Measurement science | No | measurement uncertainty budget | cmm programming gd&t worked example | measurement uncertainty |
| 12 | Ships | No | colregs explained | officer of the watch oral exam questions answers | oow oral |
| 13 | Insurance risk | No | catastrophe modelling insurance | insurance pricing glm worked example | catastrophe modelling |
| 14 | Lab biology | No | western blot protocol | western blot troubleshooting real results | western blot |
| 15 | Medical device rules | No | medical device design controls | 510k submission example walkthrough | 510k |
| 16 | Factory maintenance | No | industrial maintenance troubleshooting | plc fault finding real machine | plc troubleshooting |
| 17 | Replicating papers | Mixed | how to replicate a research paper | replicating a paper results failed | replicate a paper |
| 18 | Grid protection in Hindi | No | पावर सिस्टम प्रोटेक्शन | distance relay in hindi | relay protection in hindi |

Twelve candidates are clearly not about AI (6-16 and 18). Number 17 is mixed and not counted.

### 6 controls, believed crowded
| # | Topic | Search A | Search B | Stem |
|---|---|---|---|---|
| C1 | Beginner Python | python tutorial for beginners | python beginner project step by step | python tutorial |
| C2 | Excel | excel tutorial for beginners | excel vlookup example | excel tutorial |
| C3 | Machine learning start | machine learning roadmap | machine learning project for beginners | machine learning roadmap |
| C4 | ChatGPT tips | how to use chatgpt | chatgpt prompts for work | how to use chatgpt |
| C5 | Starting to invest | how to invest for beginners | index funds explained | how to invest |
| C6 | Arduino | arduino tutorial for beginners | arduino project step by step | arduino tutorial |

## How to collect
- Public pages only. Not logged in, no cookies kept, no API key, no paid tool. English, region US, sorted by relevance, no filters. Topic 18 uses region India.
- Run everything once, then again at least 20 hours later. Report both. Use the first run for the score and the second to show how unstable it is.
- No more than one request every three seconds. If YouTube refuses, shows a consent or robot check, or the session's rules block it, **stop and report**. Do not look for another way in.
- Save the raw result list (title, video ID, channel, views, age, length) before scoring.

**What counts as a result.** Ordinary videos of 4 minutes or more. Leave out adverts, Shorts, live streams, playlists, films and mixes. Take the first 10 from each search. Merge and drop repeats, so each topic has 10-20 videos.

**On topic.** From title and channel name only: the video teaches the topic in the search, at the level asked. Code this without looking at views. Mark doubtful ones, and report the score both with and without them.

## What is measured
| Code | Measure | Where |
|---|---|---|
| S | Number of search suggestions for the stem that are on topic (the list shows up to about 10) | Search box suggestions |
| V | Middle value of views per year, on-topic videos (views divided by age in years, smallest age 0.25) | Result list |
| R | Share of merged results that are on topic | Result list |
| O | Share of on-topic results over 3 years old | Result list |
| N | Number of on-topic results under 18 months old | Result list |
| K | Share of on-topic results from channels under 50,000 subscribers | Channel pages |
| W | Number of **small-channel wins** (below) | Channel page and feed |

**Small-channel win.** All four must hold: the channel has under 50,000 subscribers today; the video is under 3 years old; it has at least 10,000 views; and it has at least 3 times the middle views of the videos in that channel's public feed (the feed lists about 15 recent uploads). Count each channel once. If the feed cannot be read, the video is "not known", not a win.

## Scoring, fixed
| Test | Pass if |
|---|---|
| 1. People look for it | S is at least 4 **and** V is at least 2,000 |
| 2. Supply is weak | At least two of: R under 60%; O at least 50%; N at most 2 |
| 3. Small channels did well | W is at least 2 |

- **Unmet**: all three pass.
- **Popular**: test 1 passes, test 2 fails.
- **Unproven**: anything else. Show which test failed.
- No half points, and no re-weighting after seeing the data.

## When the whole test is thrown out
1. If **two or more of the six controls** score "unmet", the rule cannot tell crowded from empty. Report no winners.
2. If controls pass test 3 as often as candidates (by share), test 3 shows only that small channels can win anywhere. Say so, and do not use it.
3. If more than a quarter of topics change verdict between the two runs, call the result unstable.
4. If more than a third of channel sizes or feeds cannot be read, report raw numbers without verdicts.

## Guesses written down first [G]
- Controls scoring "unmet": 0 or 1 of 6 (80%).
- Candidates scoring "unmet": 2 to 5 of 18 (55%); 0 or 1 (30%); 6 or more (15%).
- Most likely to fail test 1 (too few lookers): 5, 11, 13, 17.
- Most likely to fail test 2 (good supply exists): 3, 7, 8, 10, 14.
- Most likely to pass all three: 2, 9, 16.

## Limits
- **Survivors only.** Search shows videos that did well enough to rank. Small channels that failed are not seen. A win shows it is possible, not likely.
- **Old is not bad.** A 2013 lecture on relays may still be the best. Test 2 cannot judge quality. Anyone using a verdict should watch the top five videos first.
- **Subscribers today are not subscribers then.** A video may have made the channel big. A channel now over 50,000 is missed as a win, so W is too low for the best cases.
- **The feed shows about 15 recent uploads** and may include Shorts, which distorts the middle value.
- **Views are rounded** on result pages, and include short, accidental and repeat views.
- **Results differ** by place, time and device. Two runs show some of that, not all.
- **The cut-offs (4, 2,000, 60%, 50%, 2, 10,000, 3 times) are judgement [G].** They were not fitted to data. Publish the raw numbers so others can try different ones.
- **One coder**, the same kind of AI that chose the topics. Ideally a second person codes "on topic" for 6 topics.
- **24 topics is small.** With 18 tries, one or two could pass by luck.

## Changes
- **2027-01-01, before any YouTube data was seen.** Note only; no rule changed. General web research on these topics had already been seen when the rules were written (for example, that free grid protection videos exist). So the guesses above are informed, not blind.
- **2027-01-01, after an outside attack (`attack/ATTACK.md`, section 8), still before any YouTube data was seen.** These changes replace the matching rules above.
  1. **Four narrow controls added**, believed to have good supply: N1 `eigenvectors change of basis worked example`, N2 `bayes theorem medical test worked example`, N3 `excel index match two criteria example`, N4 `arduino pid motor encoder example`. One search each. Broad controls alone cannot show whether narrow search words make any topic look empty. Throw the whole test out if two or more of the ten controls score "unmet".
  2. **Test 2 passes only if** R is under 60% **and** at least one of these holds: O is at least 50%, or N is at most 2. Age is one sign, not two.
  3. **Fourth verdict, "No supply seen":** S is at least 4 and fewer than 5 videos are on topic. With fewer than 5 on-topic videos, V, O and K are not scored. The narrow controls have no stem, so S is not scored for them; they pass or fail on tests 2 and 3 and on V.
  4. **A small-channel win** now compares views per year, not views. Leave out Shorts and feed items under 60 days old. At least 5 feed items must remain, or the video is "not known".
  5. **Read test 3 only against the four narrow controls.** If they pass it as often as the candidates do, test 3 is not used.
  6. **Stems changed:** `uvm verification` (topic 1), `officer of the watch oral` (12), `510k submission` (15).
  7. **Topic 18 is reported alone** and not counted among the candidates, because its language and region differ. That leaves 17.
  8. **Second run** at least 7 days after the first. Until then every verdict is marked "one run only".
  9. **What this test can find** is topics that are searched for and served by old or off-topic videos. It cannot tell a hidden need from a topic nobody wants.
  10. **If an automated on-topic check is used**, its word list is fixed and committed before the searches are run.
- **2027-01-02.** Search suggestions (S) were collected once; see `LIVE-CHECKS.md`. No search results or channel pages were opened: `robots.txt` forbids automated visits to `/results` and `/feeds/videos.xml`, so the "stop and report" rule applied. **If a free key for YouTube's official data service is supplied**, the test may use it instead, which changes the "no API key" line above. All topics, searches, measures and cut-offs stay the same.
