# Attack on the earlier conclusions, 2 January 2027

Backs up `../FINAL.md`. "Opened" means I read the source itself. "Search" means I saw only a search summary. Data checks can be rerun with `recheck.py`; the saved output is `recheck_output.txt`. The attacker is the same kind of AI that wrote the reports, so it may share their blind spots.

## 1. Job boards (`../money/tests/job_boards.csv`, never attacked before)

**The arithmetic holds.** Adverts over the $174,000 line:

| Way of counting | Share over the line |
|---|---|
| As reported (2,777 priced adverts) | 37.3% |
| Repeated titles removed (2,613) | 37.2% |
| Each firm counted equally (36 firms have priced adverts, not 39) | 38.4% |
| Lowest pay range used when an advert lists several | 34.5% |
| California only / elsewhere | 38.8% / 33.4% |
| Asks for 1-2 years / 3-4 / 5-7 / 8 or more | 5.5% / 13.8% / 39.5% / 70.2% |

I read 40 of the "years of experience" readings by eye; nearly all were sensible. No advert with a junior title was over the line.

**The meaning does not hold for this reader.**
- **58% of live adverts (1,995 of 3,469) use US-person, US-citizen or ITAR wording.** 20% mention a security clearance. Of the adverts over the line, 635 of 1,035 use the US-person wording. This counts words, not verdicts: some adverts may be looser than they sound.
- The firms rated High for trust include Muon Space (wording in 105 of 105 adverts) and True Anomaly (189 of 189). For someone who is not a US citizen or green-card holder, much of that list is closed. The earlier report never said so.
- The firms were chosen *because* they were in rising markets, so 37% describes that list, not the market. An advert is not a hire.
- The whole test measures pay. The goal is now influence, so the result matters much less.

**Useful by-product: openings outside the US, no such wording.** Tenstorrent, about 93 of 140 (Toronto, Belgrade, Tokyo, Bengaluru and others, including verification). Amperesand, 10 in Singapore, including a Power Electronics Control Intern and a Firmware Intern. Lightmatter, 14, mostly Toronto (it has a softer export-control line).

**My own error.** My first count gave 72%, because a search for "ITAR" also matched "m**ilitar**y". Fixed.

## 2. US contract data (USAspending, never attacked before)

**The figures reproduce**, and ten more years show the rise is real, not a two-year blip: missiles $10.9bn (2015), $27.8bn (2024), $47.7bn (2026); radar and navigation $9.7bn, $16.8bn, $23.5bn; ships $14.7bn, $24.2bn, $49.7bn.

**What was missed**
- **The money goes to old giants.** The top three groups took 87% of missile contracts, 69% of ships and 60% of radar in 2026. Lockheed alone took about half of the year's rise in missiles. None of this shows money reaching the small firms on the list.
- "Chips" ($3.5bn) is a product code. The biggest recipient in 2026 was Fairwinds Technologies and two of the top five are supply companies, so it is not evidence about chip makers.
- Ammunition looks flat from 2024 (9.1, 9.1, 8.4) but is double 2022 (3.8).
- These are signed amounts in plain dollars. Several years can land in one, and a whole class of research deals is left out.

**Verdict:** right numbers, close to no value for choosing a direction here.

## 3. The general conclusions

1. **Wrong target.** Most of the earlier work ranks by pay. Nothing measured influence.
2. **AI automation was underweighted.** This is the largest correction.
   - Proofs: agents proved all 1,325 theorems in one contest set, median 3.2 minutes and $1.17 each ([paper](https://arxiv.org/abs/2610.03994), abstract opened).
   - GPU code: agent-written kernels beat a contest's best agent entry, 1.71 against 1.68 times ([paper](https://arxiv.org/abs/2608.14560)). But the best plain model reached only about 10% of what the hardware allows on production work. A specialised agent in the same paper matched or beat hand-tuned code in one case study ([paper](https://arxiv.org/abs/2607.14541)).
   - Specifications: 80 of 161 official ones in a benchmark were arguably wrong, but the AI agents in the same audit wrote arguably valid ones for up to 98.8% of entries ([paper](https://arxiv.org/abs/2605.23772)). I had ranked this bet fourth on the first half alone. The second half moved it to last.
   - Energy forecasting: general models match or beat a trained one with the same weather data ([paper](https://arxiv.org/abs/2611.07784)). I dropped it as a main bet.
3. **One bet under many names.** Chips, kernels, AI efficiency and proofs all lean on AI spending.
4. **Survivor bias.** "How top people learned" has no comparison with people who did the same and got nowhere.
5. **Grade A trends are mostly rules, not openings for a person.** Texas makes new batteries grid-forming, but that may be a software tick-box.

## 4. Claims rechecked at the source

| Claim | Result |
|---|---|
| Codeforces: 43,455 active; 2400+ is 0.38% | Confirmed, official interface |
| Show HN: Nov 2022 950 posts, 61 with 100+ points; Nov 2026 4,456 and 75 | Confirmed, official interface |
| Open-source cohort: event entrants reach the core 12.1% against 9.6% | Confirmed, [abstract](https://arxiv.org/abs/2604.22120) |
| Kaggle medals: predictive value is mostly in the first year | Confirmed, [abstract](https://arxiv.org/abs/2608.17111). Fresh medals still count |
| nanoGPT speed record: 45 to 1.43 minutes, 36 people, 77 records | Confirmed, [METR](https://metr.org/notes/2026-04-21-ai-rd-nanogpt-progress/); [Epoch](https://epoch.ai/data/nanogpt-speedrun-record-time) has 40 seconds by August 2026 |
| First-silicon success 5% in 2026, 14.4% in 2024 | Confirmed, [Siemens](https://blogs.sw.siemens.com/verificationhorizons/2026/09/08/the-2026-functional-verification-study/). A survey by a tool seller; it proves neither a cause nor a shortage |
| Texas requires grid-forming batteries from April 2026 | Confirmed in the [approved rule text](https://www.ercot.com/mktrules/issues/NOGRR272): grid agreements signed from 1 April 2026 |
| Tiny Tapeout TTIHP27a | Confirmed: closes 8 March 2027, shipping estimated [23 August](https://tinytapeout.com/chips/). Delays are common. The calculator shows €395 for one tile, one kit and shipping |
| Jane Street chip contest | Confirmed: closes [18 January 2027](https://blog.janestreet.com/protocol-emulator-asic-competition/), about four designs made |
| Summer of Code 2027 | Confirmed: applications [15-30 March](https://developers.google.com/open-source/gsoc/timeline) |
| US electrical engineering adverts up in a year | Updated from FRED: +37% to 4 Dec 2026, against +5% for all adverts |
| Papers using "Lean 4": 83 in 2025, 1,474 in 2026 | Confirmed, arXiv count |

**Not rechecked:** Kaggle tier counts, contest dates at ICPC and CodeFest, the EU grid rule, patent counts, most company funding, most founder stories, Coursera sign-ups, advert income.

**Not fully read by me:** the long batch files in `research/batches` and some attack logs were read in part, and the large tables were sampled.
