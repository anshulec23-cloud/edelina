# Scoring rules for the sealed niche research

Written and committed on 2026-12-31, before any search for a niche (PLAN.md section 12). The author had not seen any content of the sealed map.
The owner chose the seven measures and the 0-5 scale. The bands, the handling of gaps and the tests below are Claude's
judgement. They do not change once wave 1 starts; a mistake is fixed only by a dated note in the change log, with results under both versions.
Two points were made clearer after the first commit but before any niche was scored: the OpenAlex years, and what counts as "an item" in a list.

**What a high score means:** strong evidence of fast change and tight supply. It does not mean a niche is good, profitable, easy to enter or
right for anyone. Falling costs can shrink profits, and a bottleneck can block newcomers. Nothing here is advice, mentions the subject, or sets
p_j, B_j, C_j or V_j.

## The seven measures

**M1 investment, M2 hiring, M3 research, M4 patents** use the same bands: average growth per year over about 3 years, ending in the latest
complete year (2024 or later if it exists, never before 2023).

| Score | Growth per year |
|---|---|
| 0 | falls by more than 10% |
| 1 | falls by 10% to 0% |
| 2 | grows by 0% to under 5% |
| 3 | grows by 5% to under 15% |
| 4 | grows by 15% to under 30% |
| 5 | grows by 30% or more |

- M1: private and public money put in (venture, company, project or government), current prices. M2: workers or job adverts. M3: papers or
  research spending. M4: patent families or applications.
- **Small base:** the score is at most 3 if the starting year is below 50 million US dollars, 1,000 workers or adverts, 100 papers or 50 patents.
- Paper counts from OpenAlex always compare 2021 with 2024. Its whole-database total for articles rises about 3% a year over those years, but jumps by
  15% in 2025 and 13% in 2026, which would lift every niche. Other databases: end in the latest year whose total is neither below the year before nor
  jumps like that.
- One unusual year or one giant deal: give the range with and without it.

**M5 falling costs:** average yearly change in the inflation-adjusted unit cost of the main product or key input, over 3 to 10 years.

| Score | Cost per year |
|---|---|
| 0 | rises by more than 5% |
| 1 | rises by 0% to 5% |
| 2 | falls by under 3% |
| 3 | falls by 3% to under 8% |
| 4 | falls by 8% to under 15% |
| 5 | falls by 15% or more |

**M6 bottleneck severity**

| Score | Evidence |
|---|---|
| 0 | a source says supply comfortably meets demand |
| 1 | isolated delays |
| 2 | repeated delays or price jumps in one region |
| 3 | the same in several regions, or waiting times at least 1.5 times normal, or over half of one step in one country or firm |
| 4 | waiting times at least twice normal, or over 70% of one step in one country or firm, and projects are delayed |
| 5 | output is stopped or rationed in several regions, and no substitute is expected within 2 years |

**M7 talent scarcity**

| Score | Evidence |
|---|---|
| 0 | measured surplus of workers |
| 1 | supply and demand look balanced |
| 2 | shortage claimed only by employer surveys, firms or trade bodies |
| 3 | one measured sign in one country: vacancy rate, time to fill or pay growth above that economy's average, or an official shortage list |
| 4 | measured signs in at least 2 countries |
| 5 | at least 2 kinds of measured sign across at least 3 world regions |

**Reading the M6 and M7 bands strictly.** Every condition written in a band must be shown. If one is not, the lower score applies and the range covers the other reading.
(Added 2026-12-31 during wave 3, after an attacker asked. Earlier scores were not all read this strictly, so only attacked niches are sure to follow it.)

## Evidence rules

- Each score has a source, its date, the period and region, and a low and high end. The range is at least the score itself.
- `full`: the source was read. `calculated`: worked out from data that was opened, with the query or sum given. `extract`: only a search summary was
  seen. Every `extract` score is marked and its range is widened by at least 1 point each way (within 0-5).
- `proxy`: the figure describes a wider or neighbouring field. It counts, but its range is also at least 1 point each way.
- Vendor market forecasts are not evidence for M1. A forecast never counts as measured growth.
- **Missing means unknown, not zero.** Leave the score empty and write what was searched. "Nothing found" is never a 0.
- The BLS OEWS files are not used, because H3 needs them untouched.

## Which niches

- At least 100, from a list fixed and committed before any is scored. A niche is one product, service or technique with identifiable buyers and sellers,
  narrower than an industry.
- **Little discussed:** not an item in any of three lists (World Economic Forum Top 10 Emerging Technologies 2025, McKinsey Technology Trends Outlook 2025,
  MIT Technology Review 10 Breakthrough Technologies 2025), **and** at most 3 articles from general news outlets dated 2025-2026 in the results of one
  standard search for "<niche name> news". A niche is "an item" in a list if the list names the niche itself, or names the technique or product that is the
  main part of its definition. A broad heading that merely contains the niche does not count.
- **Mainly about AI:** the product is an AI system, or AI is the main source of demand.
- At least a third of the scored niches must be both little discussed and not mainly about AI. If not, more are added from the reserve list, in list order.

## Evening out (added 2026-12-31 during wave 1, before any ranking was run)

The scanners filled gaps in M1, M2 and M4 differently: some used figures for the wider industry or patent field, over different years, and others left the score unknown.
So one agent, who does not see any score, gives every main niche the same three wide figures:
- M4: the World Intellectual Property Organization (WIPO) technology field closest to the niche, same years for all.
- M1 and M2: Eurostat investment and persons employed in the closest industry class, same years for all where the data allow.

It first commits its match of each niche to a class and a field, made from the niche list alone. These figures are marked `proxy`. They replace a scanner's score only if
that score is unknown or is itself a proxy. A figure about the niche itself always stays. The ranking is run both ways. The evened version is the main one and picks the 30; the
other is reported beside it.

The ranking also shows how many known scores are about the niche itself (`own_scores`), because a niche can reach 4 known scores mostly on wide figures.

**Correction, 2026-12-31, after the first scan ranking and before any attack.** 21 of the 169 common investment and hiring figures were distorted by one country in one year. Following
the "unusual year" rule above, their scores now leave that country out and their ranges cover both. A figure was corrected if one country's jump (at least 1.5 times the neighbouring year)
changed the band and moved growth by at least 2.5 points a year. That last limit was chosen after seeing first results; at 1 point 27 figures would change, at 5 points 13. The correction
moved 3 niches into the top 30 and 3 out. All 33 are studied and ranked together. Both rankings are kept (`ranking-scan.csv` and `ranking-scan-before-fix.csv`).

## Ranking

1. A niche is ranked only if at least 4 of the 7 scores are known. Others are listed as "not enough data", never as low.
2. Base score: the plain average of the seven scores. An unknown score is filled with the middle (median) known score for that measure across ranked niches.
   Ties go to the niche with more known scores, then the lower number.
3. The top 30 go to wave 2. They are scored again from deeper evidence, and the new scores replace the old ones.
4. The top 10 of those 30 go to wave 3. After the attack, scores are updated and ranked again. Any niche that enters the top 10 is attacked too, for at most
   two extra rounds.

**10,000 random weightings** (random seed 0; every mix of the seven weights equally likely):
- Test A: only the weights change.
- Test B: the weights change, each score is drawn evenly from its range, and each unknown is drawn from the known scores of other niches.
- For each niche: median rank, the range holding 90% of ranks, and how often it is in the top 10. In test A, 80% or more is "robust", 50% to under 80%
  "moderate", below 50% "fragile".

**Second scorer.** 12 niches picked at random are scored again by an agent that cannot see the first scores. The average gap and the share within 1 point are
reported. If fewer than 70% are within 1 point, the ranking is labelled unreliable.

## Attack and predictions

- A separate agent tries to destroy the case for each top-10 niche. A better or equal source changes a score. If neither side wins, the range covers both.
- Each top-10 niche gets one 12-month and one 24-month prediction: a measure, today's value, a threshold, where and when to check, a probability range labelled
  as an estimate, what simple continuation of the trend would give, and what would disprove it. Predictions do not change after they are committed.

## Known weaknesses

- Four of seven measures are growth measures and tend to move together, so equal weights favour growth. Test A shows how much that matters.
- Little-discussed niches have less data, so more of them may be left unranked. The number is reported.
- The top 30 are partly there by luck in the scan. Their scores will tend to drop on a second look, and niches outside the 30 get no second look.
- The pass mark for the second scorer (70% within 1 point) turned out to be too easy: scores shuffled at random within each measure already agree about 73% of the time. The result
  should be read against that. Noted on 2026-12-31 after the comparison was run; the pass mark was not changed.
- The distortion check can miss a jump when Eurostat hides a country's figures. Settling agents found cases in two attacked niches and changed only those, so other niches that share the same
  industry class may be treated slightly differently.
- Attacked niches had their scores checked harder than the others, so a niche that has not been attacked can rise past them. That is why newcomers to the top 10 are attacked too.
- "Little discussed" is probably claimed too often, because many search results show no date and were not counted.
- The edge of the top 10 is close to arbitrary. After the last attack, 7 niches shared the score of the niche in 10th place, and the tie rule decided which of them
  were in. In test A, 1 of the final ten is robust, 4 are moderate and 5 are fragile. Niches just below the line were not predicted.
- Of the 231 scores in the in-depth round, 115 rest on sources read only as search summaries.
- Some 12-month predictions depend on official figures for 2026, a year that had ended but was not yet published. They test the forecast less than the 24-month ones do.
  Some measures are wider than the niche, or indirect. The prediction files say where.
- All agents are the same kind of model, so agreement between them is not independent evidence.
