# Attack on the company lists (batches 07a to 07e)

Written 2027-01-01. I did none of the original work. About 52 searches (budget 45). Like the originals, my checks are `search` summaries, not opened pages, except Eurostat, which I opened. All passes were recomputed from the CSVs by script. Labels: [F], [E], [G].

## Verdict
- **The sums are right. The labels and the rule are the weak part.** Of 186 rows, no pay midpoint is wrong by arithmetic.
- **"This firm pays very well" is shown for about 13 names, mostly in Asia,** where a company average exists. For nearly every US firm only "this firm advertises at least one senior job over the line" is shown.
- **No passing firm shows a beginner's job, with a pay figure, at or near the line.**
- The Japan line is too low for the test it claims to run. Correcting it removes four firms.
- Trust: 10 High, 21 Medium, 17 Low, 16 Drop (64 names, including ones the batches held back). `../streams/trust.csv`.

## Serious
**S1. One good advert makes a whole firm "pass".** METHOD says a firm must pay "at least twice the country's average full-time wage". The batches pass a firm if *any* advert clears it.
- Tested against wider evidence, the claim often fails for the firm as a whole:

| Firm | Batch evidence | Wider evidence |
|---|---|---|
| Astranis | Up to $230,000 | Median of 45 adverts [$170,000](https://www.recruitingfromscratch.com/roles/astranis-salary); self-reported median total pay [$160,000](https://www.levels.fyi/companies/astranis/salaries/technical-program-manager) |
| K2 Space | $210,000 | Median of its adverts $163,000 (batch 07d's own note) |
| FTAI | $190,000 | Median employee $77,422 (07b's own note) |
| Fluidstack | Up to $280,000 | Its release gives [about $144,000](https://fluidstack.io/blog/fluidstack-selected-by-anthropic-to-deliver-custom-data-centers-in-the-us) average for permanent data-centre jobs |
| CHAOS | $235,000 | Other adverts: [$110-160k](https://jobs.8vc.com/companies/chaos-2/jobs/84073769-manufacturing-engineer-radar-systems) and [$120-170k](https://jobs.8vc.com/companies/chaos-2/jobs/84073776-subcontracts-manager) |
| NanoAvionics | €79,200 | Own average about €54,100, below the line |

- **Fix:** use two lists. "Company average over the line" and "has senior jobs over the line". Never add the two counts together.

**S2. Nothing here tells a beginner what they would earn.** Pay that *was* seen for junior jobs at passing firms:

| Firm | Junior pay seen | Share of the line |
|---|---|---|
| eMemory | About NT$40,000 a month and up | 0.32 at 12 months. This is below the *national average* too |
| Nucleus | $75-90k | 0.47 |
| Techno Ryowa | ¥4.5-6.5m | 0.57 |
| ERCOT | $87-120k | 0.59 |
| True Anomaly, level II | $85-130k | 0.62 |
| K2, junior test engineer | $100-150k | 0.72 |
| Fluidstack operator, 3-5 years | $130-180k | 0.89, and not a beginner's job |

- Firms with an entry route and a *known* entry wage at or near the line: **0**. Entry routes with pay not found: SMBC, Hanwha Systems, HPSP, Sanki, Daidan, Asahi, BOC, InCommodities.
- SMBC's 2027 pack says only "competitive starting salary". Setting it beside a €289,000-type average will mislead.
- Nearest things to a route: San Jose electricians (five-year apprenticeship first), Gridmatic (4+ years), and CHAOS signal processing (graduate degree; that range was not seen again).
- **Fix:** put this table in the report beside the pass list. Add an "entry pay" column, with "not found" where true.

**S3. The Japan line is too low.** 06-markets says ¥9.7m "includes part-timers, so the line is a little low". It is about 15% low.
- The same tax survey gives **¥5.59m for regular staff** in 2025 ([tax agency](https://www.nta.go.jp/information/release/kokuzeicho/2026/minkan_2026/pdf/01.pdf)), so a full-time line is about **¥11.2m**. Regular staff leaves out full-time contract workers, so this may be slightly high [G].
- **Flips to fail:** Techno Ryowa (¥10.92m), ispace (¥10.76m), Shin Nippon (¥9.85m, and ¥10.94m on newer data), Digital Grid (¥9.83m).
- **Still pass:** Lasertec, Astroscale head office, Sanki, Asahi, Daidan.
- **Fix:** use ¥11.2m and move the four to "near the line".

**S4. Boom's lost customer is played down.** 07b says: "One weak source says launch customer Crusoe walked away; trade press says it is on track." Boom's own chief executive announced the split on 25 September 2026, and [TechCrunch](https://techcrunch.com/2026/09/25/crusoe-abandons-1-25b-plan-to-use-boom-turbines-at-ai-data-centers/) reported Crusoe dropping its $1.25bn plan for 29 turbines.
- **Fix:** replace the sentence. Move Boom from pass to "weak". It is only 4% over the line.

**S5. The same fact gets a different verdict in different files.**

| Rule | Passed | Failed or held back |
|---|---|---|
| Owned by a giant | Intersect (Alphabet) | Celestial AI (Marvell) |
| No money or contract found since July 2025 | Montera, E3 | Lightmatter, Tyba, Astro Mechanica |
| Employer cost counted as pay | InCommodities, BOC Aviation | WECC, held back "only because benefits are included" |
| Over 5,000 staff | KAI, LIG Nex1 say "yes" in the CSV | Disco, Takasago, Taikisha, Doosan |
| Bonus or commission in the range | E3 "yes" | Tyba "only with commission" |
| Over the line by about 1% or less | ThinkLabs, K2's and CHAOS's $175,000 jobs: "yes" | FST: "weak copy", left out |

- **Fix:** drop Intersect, InCommodities, KAI and LIG Nex1. Treat Montera and E3 like Lightmatter. BOC survives, because a 30% cut still leaves it far over.

## Medium
**M1. Firms filed under a market they are not in.** SMBC, BOC and Aviation Capital lease whole aircraft; they are not engine makers or repairers. Stream, Montera and Fluidstack own data centres; they are not trades. InCommodities trades power and has "no battery job". The Japanese contractors' drug-plant link is "thin". **Fix:** relabel as "aircraft leasing" and "data-centre owners". Do not use them as proof that *engine repair* or *trades* pay well.

**M2. Grid bodies are not little-known companies catching a boom.** NERC, California ISO and ERCOT are non-profits paid by regulated fees. Their pay was high before this money arrived [G]. **Fix:** keep them under "grid bodies", outside any count of firms.

**M3. Directors count as ordinary jobs.** METHOD asks for a "non-executive job". Nucleus and Springfield pass only on director or associate-director posts; Avid on two directors; Aviation Capital on department heads; NanoAvionics on a head. **Fix:** label them "leadership jobs".

**M4. Out-of-date figures.**
- Shin Nippon: ¥10.94m for the year to March 2026 [is available](https://companydata.tsujigawa.com/financial/1952/); 07e uses ¥9.85m.
- FTAI staff: not a conflict. The [annual report](https://www.sec.gov/Archives/edgar/data/1590364/000162828026012940/ftai-20251231.htm) gives 985 employees and contractors; 494 is Canada only.
- Peak Energy: [about 125 staff](https://insideclimatenews.org/news/18062026/inside-clean-energy-general-motors-sodium-ion-batteries/) in June 2026, not 201-500.
- VEIR's $110m round: [October 2026](https://theaiinsider.tech/2026/10/08/veir-raises-110m-in-series-c-funding-to-scale-superconducting-power-systems-for-ai-data-centers/).
- Aviation Capital: ITOCHU [completed](https://avitrader.com/2026/11/12/itochu-completes-investment-in-acg/) its purchase of half; no longer a single weak source.
- Rondo: [broke ground with Covestro](https://www.energy-storage.news/rondo-energy-covestro-break-ground-on-100mwh-thermal-energy-storage-site-in-germany/), January 2026. This helps it.

**M5. Averages may describe a small or unusual group.** Japanese averages cover the parent only: 31 people at Astroscale, 183 of 333 at ispace, 516 of 1,163 at Lasertec. HPSP is 127 people. HD Hyundai Electric paid bonuses above 1,000% of base pay two years running. These are good-year averages. **Fix:** say "parent only" and "bonus year" in each row. Drop Astroscale.

**M6. Overtime is assumed differently each time.** 240 hours at double pay (07a), 500 at 1.5x (07b, 07d), 250 at 1.5x (07e). With 500 hours, 07e's pipefitters reach about $236,500; with none they fail by $174. **Fix:** one assumption everywhere, and judge trades on base first.

**M7. US adverts are old or undated.** 33 of 68 passing dollar rows have no advert date. Muon's is from summer 2025. CHAOS's run from "about 200 to 740 days old". Staff size is missing or partial for 14 passing names, so the 5,000 limit is partly assumed.

## Minor (CSV)
- The `passes` column holds 17 different phrases. Use yes / no / conditional, with a separate note.
- San Jose pipefitters: `midpoint` holds the base ($173,826), not the middle of the shown range ($189,496).
- SMBC and BOC: pay is in dollars while `line` holds text such as "129000 EUR". A script cannot test them. By hand, both pass.
- Grade for an average seen on a copying site is "A-" in 07c but "A" in 07d and 07e. Use A-.
- Lithuania's line of €63,077 is not the Eurostat one: 2025 is €32,170, so €64,340. Nothing flips.
- California line workers repeat row 22 of `research/` batch 7, which METHOD excludes.

## The pay lines
| Country | Used | My check | Effect |
|---|---|---|---|
| US | $174,000 | Same single second-hand site repeats the OECD's $86,977. No primary seen | None known |
| Japan | ¥9.7m | Regular staff ¥5.59m, so about ¥11.2m | Four firms flip |
| Korea | ₩101m | ₩50.61m [excludes overtime](https://www.segye.com/newsView/20260322509453); company averages normally include it [G]. About ₩104m if overtime adds 3% [E] | Hanwha falls to 3% over. No flip |
| Taiwan | NT$1.52m | Includes part-timers. Full-time nationals average [NT$806,000](https://ec.ltn.com.tw/article/breakingnews/5658778), so NT$1.61m | None; all near 2x the line |
| Ireland, Germany, Austria, Denmark | €129k, 113k, 121k, 147k | Eurostat opened: 64,387; 56,360; 60,727; 73,500. Right | None |
| UK | £90,000 | Rests on a 2024 average; I found only the 2026 median, £40,911 | No UK firm passes, and none was near |

**Moving every line** (56 passing names with a line in the same currency; best row per firm):

| Line moves | Names that fail | Who |
|---|---|---|
| +2% | 4 | ThinkLabs, FST, Digital Grid, Shin Nippon |
| +5% | 6 | and Boom, xLight |
| +10% | 12 | and Hanwha, Muon, Northwood, LIG Nex1, VEIR, FTAI |
| -5% | 0 fail; 10 new names reach it | Fluence, Kokusai, Lumilens, Phaidra, Rangeview, Shibaura, Shield AI, Swissgrid and two union scales |

- At +10%, 29 of 89 passing rows (a third) fail, but only a fifth of firms, because a firm is judged on its best job.
- One national line hides place. Most US passes are in coastal California, where wages are far above average [G]. A San Jose engineer at $176,000 is not "twice average" locally.

## Selection bias
- **Where pay must be published.** The US list leans on states that require ranges. It cannot be compared with Europe, where almost nothing was found.
- **Search picks the top.** 58 of 68 passing dollar rows carry a senior word in the title (principal, staff, lead, director, manager, counsel). Two more (NERC, the repeat Fluidstack row) are not junior jobs either.
- **The middle of a range is not an offer.** At 12 of 35 US names judged on adverts or scales, no passing advert has a low end above the line. Someone hired near the bottom there would fail the test.
- **Seventeen US names rest on one row in the CSV** (three of these have more adverts in the text).

## What I checked and found sound
- Real firms: every name I searched exists and does roughly what is claimed.
- Confirmed by a further report or copy: Lasertec (2025 year), Hon. Precision, Global Unichip, eMemory, HD Hyundai Electric, Sanki, Daidan, ispace. These often trace back to the same filing, so they confirm copying, not the filing.
- Fresh money confirmed: Ayar Labs, VEIR, xLight, Form Energy, Peak Energy, Saronic.
- Layoffs in late 2026: none found for about 15 firms searched. That is weak evidence. True Anomaly cut about a quarter of its staff in April 2024.

## Trust table
High = company average or several adverts, checked. Medium = believable, limited to senior jobs or one source. Low = thin, close to the line, or a rule problem. Drop = do not list as a pass.

| Trust | Firm | Batch | Reason |
|---|---|---|---|
| High | Lasertec | 07c | ¥16.81m (year to Jun 2025) confirmed from a second copy of the filing. Could not confirm ¥18.81m, so quote 16.81 |
| High | Hon. Precision | 07c | Exchange figure for non-managers, found again in other reports. Share pay not ruled out; no advert seen |
| High | Global Unichip | 07c | Same exchange source, found again. Staff count still not found; TSMC is a part owner |
| High | eMemory | 07c | Same exchange source, found again. Its entry job pays about a third of the line |
| High | HD Hyundai Electric | 07a | Average above ₩130m confirmed in a second report. Bonus heavy; part of a famous group |
| High | NERC | 07a | Filed budget; sum is right. Regulator-like non-profit, executives included, so not a typical "company" |
| High | SMBC Aviation Capital | 07b | Filed accounts; fits the Irish leasing average of about €249,000. Wrong market label; the graduate pay is not published |
| High | Sanki Engineering | 07e | ¥12.28m found in two copies; also passes the stricter Japan line |
| High | Daidan | 07e | ¥11.77m found in two copies; also passes the stricter Japan line by 5%. Bonus heavy |
| High | Ayar Labs | 07c | 6 of 7 adverts pass, three with even the low end over the line; $650m raised in 2026 confirmed. Senior jobs only |
| Medium | HPSP | 07c | Same aggregator only. 127 staff, so a few payouts move the average; main fund owner is selling shares |
| Medium | Leeno Industrial | 07c | ₩115.6m, press says ₩117m. Strike in 2026; no advert in a year |
| Medium | Asahi Kogyosha | 07e | Passes even the stricter line, but I could not confirm the figure from a second source |
| Medium | BOC Aviation | 07b | Staff cost, not pay, and the line is twice the median. Gap is big enough to survive. Wrong market label |
| Medium | California ISO | 07a | Principal policy job clear; the economist job is 4% over. About 775 staff confirmed. Non-profit; adverts not confirmed open |
| Medium | ERCOT | 07a | One principal advert, 10+ years, possibly closed. Non-profit |
| Medium | Amperesand | 07a | Two adverts on its own board, one with the low end over the line |
| Medium | Heron Power | 07a | Two adverts pass and another site shows a third at $180,000; test engineers fail |
| Medium | Peak Energy | 07a | Two adverts on own board pass. Staff is nearer 125-200 than 201-500 |
| Medium | Form Energy | 07a | One advert, 12+ years. Firm is well funded; public listing talk for 2027 |
| Medium | Gridmatic | 07a | Low end over the line and only 4+ years asked, the best US case for a mid-career hire. Advert copies disagree; funding unclear |
| Medium | Rondo Energy | 07a | Two adverts pass. Now passes "alive": broke ground with Covestro in January 2026 |
| Medium | Beehive Industries | 07b | Four principal adverts pass, 11+ years. Air Force contract confirmed; bought two workshops in July 2026 |
| Medium | nEye | 07c | One copied advert, but its low end is far over the line; $80m round in 2026 |
| Medium | Saronic | 07d | One lawyer advert, year guessed. Says nothing of engineers or shipyard staff. Firm is well funded |
| Medium | True Anomaly | 07d | Four adverts on own board, undated. Cut about a quarter of its staff in April 2024 |
| Medium | Astranis | 07d | Six adverts pass, but the median of 45 adverts is $170,000, under the line |
| Medium | Northwood Space | 07d | Independent adverts agree. Jobs are priced by level: level 3 is $122,400-153,000 and fails |
| Medium | Stream Data Centers | 07e | $200-240k is on its own board; another copy says $175-215k and also passes. Apollo-owned |
| Medium | Fluidstack | 07e | Adverts pass, but the firm's own release puts permanent data-centre jobs at about $144,000 on average |
| Medium | Sprig Electric (union scale) | 07e | Good as a San Jose union rate, which I could not re-check. Not proof of this firm's pay; full year of work assumed |
| Low | Techno Ryowa | 07e | Sum is right, but it fails a regular-staff line, and its adverts are ¥4.5-7.5m |
| Low | Shin Nippon Air Technologies | 07e | Use ¥10.94m (year to Mar 2026), not ¥9.85m. Fails a regular-staff line by 2% |
| Low | ispace | 07d | ¥10.76m confirmed, but it fails a regular-staff line by 4%; large losses |
| Low | Hanwha Systems | 07d | 6.5% over, about 3% once overtime is matched; 4,855 staff and a giant group; I found no second source |
| Low | VEIR | 07a | One copied advert, not confirmed open. Firm itself is fine: $110m raised in October 2026 |
| Low | E3 | 07a | Range includes bonus, staff size and contracts not found |
| Low | Aviation Capital Group | 07b | Department-head jobs only. ITOCHU deal closed in November 2026. Wrong market label |
| Low | Boom Supersonic | 07b | 4% over the line, and its $1.25bn launch customer left in September 2026. Well known |
| Low | FTAI Aviation | 07b | Range may be the site's own estimate; the median employee earns $77,422 |
| Low | xLight | 07c | Only 3-5% over; prototype firm; the other advert fails |
| Low | Lightmatter | 07c | Pay is strong. No closed money since October 2024 found by me either |
| Low | Echodyne | 07d | Two principal jobs pass, a senior radar engineer fails. Being bought by Shield AI, due early 2027 |
| Low | CHAOS Industries | 07d | Undated or old adverts; one pay range was not seen again, one is $1,000 over; other adverts seen now are $110-170k |
| Low | K2 Space | 07d | Median of its adverts is $163,000; one of two passes is by $1,000 |
| Low | Nucleus RadioPharma | 07e | Director jobs only, about 57 staff; principal engineer fails at $150,000 |
| Low | Avid Bioservices | 07e | Director jobs only, undated. Fund-owned. No 2026 layoffs found |
| Low | Montera Infrastructure | 07e | Pay passes, but no money, tenant or building found since its April 2025 launch. Fails the "alive" rule |

**Drop:** **ThinkLabs AI** (07a): 0.6% over the line. **Digital Grid** (07a): 1.3% over; old figure with unclear year; fails a regular-staff line by 12%. **InCommodities** (07a): Employer cost, not pay, from a year when profit was 25 times higher; no battery job. **Tyba** (07a): Base fails; aliveness not shown. **Intersect** (07b): Owned by Alphabet since March 2026. Celestial AI was ruled out for the same reason. **Muon Space** (07d): Only advert is from July-August 2025. **Astroscale Holdings** (07d): Average of 31 head-office staff, not the working company. **Kongsberg NanoAvionics** (07d): Its own average fails; one department-head job passes. **KAI** (07d): 5,241 staff, over the limit, yet the CSV says "yes". **LIG Nex1** (07d): 5,382 staff, over the limit, yet the CSV says "yes". **PharmaLogic / Agilera (Springfield plant)** (07e): A plant between owners, sale not closed; pay was set by the seller. **FST Technical Services** (07e): $1,000 over on a weak copy; same job elsewhere fails. **Line workers, California scale** (07a): Base fails; line work is already in research/ batch 7, so not new. **San Jose pipefitters (union scale)** (07e): Base is $174 short; passes only with assumed overtime; no firm. **Astro Mechanica** (07b): Rightly not counted: no closed round found. **Sargent & Lundy** (07b): Rightly not counted: 2024 advert, network job.
