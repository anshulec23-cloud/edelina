# Five bets for becoming pivotal in tech

2 January 2027. The attack, the rechecks and what I did not read are in [final/ATTACK.md](final/ATTACK.md). **[O]** = I opened the source or data. **[S]** = search summary only. **[E]** = my estimate.

## The short answer

1. **Open chips, designed, tested and really made**
2. **Power electronics, built and measured in public**
3. **Making AI faster and cheaper on real hardware**
4. **Robot motors and joints, compared in the open**
5. **Writing the right specifications for machine-checked code and chips**

Test bets 1 and 2 first. The order is my judgement, not a calculation.

**What changed.** AI is now good at several skills the earlier reports called scarce, such as writing proofs and tuning GPU code. So I favour work where reality is the judge: a chip that runs, a converter that is measured. I dropped defence and space (58% of the live adverts checked use US-person wording), energy forecasting (general AI models now match trained ones) and contests as a career.

**Honest odds.** I found no study of how people become "pivotal". My guess is **0.1-2% [E]** even after years of steady work, and **10-25% [E]** for becoming a recognised core contributor in one niche in 3-5 years. The second leans on one study where about 10-12% of open-source newcomers reached the core [[O](https://arxiv.org/abs/2604.22120)], and assumes you persist longer than most. Merged work in a serious project within a year would raise both. No outside use after a year would lower both.

**People may matter more than the field.** Junior researchers who wrote a paper with a top scientist did better for the rest of their careers than matched peers, and those from less famous universities gained most [[O](https://pubmed.ncbi.nlm.nih.gov/31729362/)]. Choose a graduate school by supervisor, using bets 1 and 2 as proof. Also, a scientist's biggest paper is equally likely to be any one in their sequence [[O](https://pubmed.ncbi.nlm.nih.gov/27811240/)], so make many serious attempts.

## The bets

### 1. Open chips, designed, tested and really made
- **Evidence.** Only 5% of chip teams in an industry survey said their chip worked first time in 2026, against 14.4% in 2024 [[O](https://blogs.sw.siemens.com/verificationhorizons/2026/09/08/the-2026-functional-verification-study/)]. The survey is by a tool seller and does not prove a shortage of people. Free tools cover the whole path, and typical shared runs carry only 76-316 designs [[O](https://tinytapeout.com/chips/)], so good work can be seen.
- **Would disprove it.** AI-written tests find as many planted bugs as yours do, or no maintainer accepts your work in six months.
- **Downside.** Slow and partly paid: one small design with its board is €395 [[O](https://app.tinytapeout.com/calculator)], and deliveries often slip.
- **Skills and how.** Verilog, then testing with cocotb, then formal checks with SymbiYosys. Learn by breaking a small open chip and writing the test that catches it.
- **Proof.** A working chip, confirmed bugs in known open cores, a place on the [riscv-formal](https://yosyshq.readthedocs.io/projects/riscv-formal/en/latest/) or lowRISC contributor list.
- **Videos.** "I hid ten bugs in a chip. Can my tests find them?"
- **Companies.** Tenstorrent (about 93 of 140 openings outside the US) and Lightmatter in Toronto [O]; lowRISC in Cambridge, which says it sponsors visas [S]; Axelera AI, Netherlands [S].

### 2. Power electronics, built and measured in public
- **Evidence.** Texas requires grid-steadying ("grid-forming") control for new batteries with agreements signed from April 2026 [[O](https://www.ercot.com/mktrules/issues/NOGRR272)]. US electrical engineering adverts rose 37% in a year, against 5% for all adverts [O]. AI cannot do the measuring for you, and demand comes from grids as well as AI.
- **Weak spot.** I found no neutral proof of a skill shortage and few examples of one person becoming famous this way. Many data-centre power start-ups do lean on AI spending.
- **Would disprove it.** No engineer uses or corrects your data, or the grid feature proves to be a cheap software setting.
- **Downside.** Needs lab gear. Mains and high voltage can kill; stay at 24 V or below until supervised.
- **Skills and how.** Converter design, magnetics, control, careful measurement. Colorado's [Coursera series](https://www.coursera.org/specializations/power-electronics) and MIT's free course 6.622 [S]. Predict on paper, build, measure, explain the gap.
- **Proof.** An open loss-and-failure data set; the MagNet modelling challenge (teams of 3-5) and the IEEE Future Energy Challenge [S; no 2027 dates found].
- **Videos.** "Where did the missing 8% go?" Each episode hunts one loss or one dead part.
- **Companies.** Amperesand, with power-control and firmware intern adverts in Singapore [O]; Heron Power, Antora, Peak Energy, Submer.

### 3. Making AI faster and cheaper on real hardware
- **Evidence.** The best breakout stories: Keller Jordan published a training method as a blog post and speed record, then joined OpenAI [S]; the vLLM team raised $150m [S]. These are winners only; nobody counted the rest. The best plain AI model got only about 10% of what the hardware allows on production code, though a specialised agent matched expert-tuned code in one case study [[O](https://arxiv.org/abs/2607.14541)].
- **Would disprove it.** AI agents take most new records. Four of 77 were already shared with agents by March 2026 [[O](https://metr.org/notes/2026-04-21-ai-rd-nanogpt-progress/)].
- **Downside.** The most crowded bet, the fastest to be automated, and records need rented GPUs.
- **Skills and how.** Python, C++, computer architecture, experiment design. Reproduce one record, change one thing, publish failures too.
- **Proof.** The [nanoGPT speed record](https://github.com/KellerJordan/modded-nanogpt); merged work in vLLM or Tenstorrent's open code.
- **Videos.** "One model, five machines: speed, energy and cost, measured."
- **Companies.** Tenstorrent, Inferact (vLLM), Axelera AI.

### 4. Robot motors and joints, compared in the open
- **Evidence.** The thinnest. Ben Katz's open low-cost actuator, a master's thesis, was built on by others, and he went on to Boston Dynamics [S]. I found methods for testing actuators but no open set comparing many designs.
- **Would disprove it.** Such a set already exists, or robot makers say they would not use one.
- **Downside.** Parts, machining and a test rig cost more than the other bets, and robot hype may cool.
- **Skills and how.** Motor control, mechanics, heat, test rigs. Start with SimpleFOC and one cheap motor; bet 2 teaches half of it.
- **Proof.** A public test rig and table that others submit motors to.
- **Videos.** "We tested the claims on ten cheap robot motors."
- **Companies.** mjbots (open motor controllers) [S]. I have no checked list; that is a gap.

### 5. Writing the right specifications
- **Evidence.** AI agents proved every theorem in one contest set for about $1.17 each [[O](https://arxiv.org/abs/2610.03994)]. So the hard part moves to saying *what* to prove: 80 of 161 official specifications in another benchmark were arguably wrong [[O](https://arxiv.org/abs/2605.23772)]. Papers naming "Lean 4" went from 83 to 1,474 in a year [O].
- **Would disprove it.** AI writes specifications that experts accept without changes. **This is close:** in that second study, AI agents wrote arguably valid ones for up to 98.8% of the small problems. What is left is large, messy, real systems, which is why this bet is last.
- **Downside.** Few outside buyers found so far, a small audience, and steep maths.
- **Skills and how.** Logic, the Lean language, chip assertions. Do the free Lean books, then specify things you built in bet 1.
- **Proof.** Accepted fixes to public specifications or Lean libraries.
- **Videos.** "This code is proven correct. It is still wrong."
- **Companies.** Normal Computing (chips), Harmonic and Logical Intelligence, all with London roles; the Lean FRO, remote [S].

Bets 1, 3 and 5 partly rise and fall together with AI spending. Bets 2 and 4 spread the risk.

## 90-day test of bets 1 and 2

**Start 1 March, end 30 May 2027.** [PLAN.md](../PLAN.md) says directions are chosen only after the 14 February profile report, and tested from week 9. Starting now would break your own rule. If week 1 slips to 11 January, move everything 7 days. Limits: about 4 hours a week on each bet, videos included, inside the plan's 10 hours; total loss under 4,000 rupees. These can be two of the plan's three directions, but a third would mean fewer hours on each. The test ends one week after the plan's week 20. <br><br>**Corrections, 2 January 2027.** This test clashes with the plan in three ways, left as written until you decide (`../protocol/PROPOSALS.md`). (1) The hours do not fit: two bets at 4 hours plus about 6 hours of study pairs is 14 a week, not "inside the plan's 10 hours". (2) The plan asks for three unlike directions, and this has two. (3) The dates assume a 4 January start; with 11 January they are 8 March to 6 June.

| | Bet 1: chip | Bet 2: converter |
|---|---|---|
| Days 1-30 | Write a one-page specification; design a small block; free tools produce a clean layout | Publish predicted losses *first*; build a 12 V to 5 V converter |
| Days 31-60 | Someone else, or a separate AI chat, hides 10 bugs. Your tests against AI-only tests | Measure at 10 loads; explain the gap; record two failures |
| Days 61-90 | Offer one fix or bug report to an open chip project; one video | Publish raw data; fit a simple model to open MagNet data; one video |
| **Pass: outside event by day 90** | A maintainer merges a fix or confirms a bug | An engineer or academic you do not know repeats, uses or corrects the data in writing |
| **Skill check** | You catch at least 8 of 10 *and* at least one that AI-only tests miss | Predicted total loss is within 25% of measured |
| **Stop early** | No clean layout by day 45 | No access to an oscilloscope by day 14: do the data half only |

The pass marks are my judgement; fix them in the ledger before day 1. **One passes:** choose it. **Both pass:** choose the one you worked on more without being pushed. **Neither passes:** drop both and do not extend. Views do not count: two videos are far too few to judge. Pay for a real chip only after a pass and only if you raise the loss limit yourself.

**Dates.** Summer of Code applications run 15-30 March [O]; apply only if you have already spoken to a project, since about 7.5% got in last year [S]. The Jane Street chip contest closes 18 January, too soon, but its public brief is good practice.

## Where the evidence is weak or missing

- **No study shows** that ranks, videos, chips or open-source work *cause* influence. Most evidence is stories about winners.
- **No skill here is proven scarce.** The strongest sign is demand for experienced people, not beginners.
- **Video demand is untested.** No topic is proven to be wanted, and the YouTube test has not been run.
- **AI moves faster than these sources.** Recheck bets 3 and 5 every six months.
- **Unknown about you:** citizenship, lab access, real hours, and which work you enjoy. Any one could change the order.
- **The attacker was also an AI.** One working engineer in each of bets 1 and 2 reading this page would be worth more than another AI review.
