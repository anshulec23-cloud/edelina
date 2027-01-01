# Own signal tests: results

*First set (T1-T12), then the second set (B1-B6) at the end.*

Rules were committed first (`RULES.md`). Run on 2027-01-01 with `run_tests.py` and `follow_ups.py`; full table in `results.csv`.
Everything here is an **[E] estimate** calculated from opened data (`full`).

| # | Signal | Result | First half / second half | Verdict after the harder checks |
|---|---|---|---|---|
| T1 | US valuation (CAPE) -> next year's real return | 1.4% better than the past average | +9.3% / **-15.6%** | **Fails.** Worse than the plain average in the recent half |
| T2 | CAPE -> next 10 years | 17% better overall; typical error 4.1 points a year against 4.5 | +37% / **-10.2%** | **Weak.** Helped for forecasts made before about 1972, hurt after. The size depends heavily on the start year, and only about 9 windows are independent |
| T3 | Earnings yield minus bond yield -> next year | 0.3% better | +4.7% / -9.3% | **Fails** |
| T4 | Hold shares only above their 10-month average | Risk-adjusted return 0.57 against 0.41, but return above bonds lower: 5.7% against 6.3% a year (total about 10.5% against 11.1%) | 0.56 v 0.36 / 0.57 v 0.50 | **Weak.** p = 0.06, no costs counted. Small changes in setup move p from 0.02 to 0.39. Smoother ride, not more money |
| T5 | Commodity up over 12 months -> next 12 | Reverses: rank correlation -0.12 | -0.08 / -0.15 | **Weak but consistent.** Survives a one-month gap (-0.15) |
| T6 | Commodity up over 3 years -> next 3 | Reverses: -0.27. Top fifth then lagged the bottom fifth by about 22% | -0.29 / -0.25 | **Real pattern in spot prices, not shown to be tradable, so Weak.** Survives the gap (-0.25) and every alternative setup the attacker tried. 21 windows |
| T7 | Oil up over 50% in a year -> world growth next year | 0.45% per person after, 1.98% otherwise | 5 events only | **Too few events.** Consistent with harm, not proof |
| T8 | Private credit boom -> growth next 3 years | +0.02 | +0.03 / +0.01 | **Fails** in this simple form |
| T9 | Investment boom -> growth next 3 years | +0.08, passed at first | +0.06 / +0.10 | **Fails.** Falls to -0.02 once past growth is removed |
| T10 | Foreign investment share -> growth next 3 years | +0.15 | +0.17 / +0.12 | **Weak.** Halves to +0.08 once past growth is removed (p = 0.02-0.03) |
| T11 | Past 5-year growth -> next 5 years | +0.35 | +0.36 / +0.34 | **Works.** Still +0.34 since 1995. It means fast growers tend to stay faster, with many exceptions |
| T12 | Research field growing fast -> still fast 4 years later | +0.48 | +0.48 / +0.48 | **Weak to promising, and only for research activity.** 41-49% of the hottest fifth stay there, against 20% by luck. After a 4-year gap it is +0.28 and no longer clearly above luck (p = 0.08, 3 windows) |

## Two more tests, by the goods-sector agent
Rules were fixed in the scripts before running, but not committed beforehand, so trust them a little less. I re-ran both and got the same numbers.

| Test | Result | Verdict |
|---|---|---|
| World Bank October commodity forecasts against "no change" (`forecast_test.py`) | 145 cases, four editions: median error 0.151 against 0.140. The Bank was closer only 37% of the time | **Fails** in this small sample; war hit two of the four years |
| Commodity up 50% in a year (`boom_test.py`) | 24 months later the price was lower 56% of the time, against 43% normally. Falls of over 25% were about twice as common. Nothing at 12 months | **Weak.** A warning about risk, not timing |

T5 and the boom test do not clash. T5 compares commodities with each other; the boom test asks whether one price fell outright.

## What this teaches
1. Slow things persist (growth, research fields). Commodity prices do not: after big rises they tended to lag other commodities. Outright falls were only somewhat more common.
2. A signal can look strong until it meets a simple rival. T9 passed my own rule and then vanished.
3. Cheap or expensive shares said little about the next year, and the long-run link has been unreliable since the 1970s.

## After the attack
A separate agent re-ran everything and got identical numbers. Only T11 keeps the verdict "Works". T6 and T12 were downgraded because they miss the definition in `METHOD.md`. Rules were committed only minutes before the results, so the order shows honest intent, not long planning.

## Limits
- T5 and T6 were first run on a World Bank file ending December 2025, then on a newer one ending November 2026. The verdicts did not change; the newer figures are shown.
- T5 and T6 use spot prices. Nobody can earn them directly: storage, futures roll and trading costs are left out. Some commodities move together, so there are fewer truly separate cases than it seems.
- T10 may run backwards: investors may simply pick countries already expected to grow.
- T12 counts papers in one database. It says nothing about jobs, profits or usefulness, and the fastest recent field labels may reflect changes in indexing.
- Country data are today's revised figures, not what people saw at the time.
- Monthly average share prices overstate trend signals; T4 skips a month to reduce this.
- T1-T12 used only data that could be opened at first. The second set below came later.

# Second set (B1-B6)

Run on 2027-01-01 after the owner allowed more data sites. Rules were committed first. Code: `run_tests_b.py`. Full output: `results_b.txt`. The labels below are the ones left after a second attack (`attack/ATTACK-B.md`). "Score" is AUC: 0.5 is a coin toss, 1 is perfect.

| # | Signal | Result | Verdict |
|---|---|---|---|
| B1 | US yield curve -> recession within 12 months | Score 0.87 (range 0.79-0.94). Forecasts 25% better than the past average overall, but **17% worse since 1998** | **Predicts by the rule, with one large recent miss.** Two of eight inversions were false alarms (1966 and 2022). It fails if the data starts in 1970 or later. US only |
| B1 | Building permits falling | Score 0.76; forecasts 10% better | **Weak.** Without the 2008 recession the gain is 3% |
| B1 | Financial conditions index | Score 0.78 with hindsight, **0.51 when forecast step by step** | Met the written rule, but **not useful** |
| B1 | Jobless claims, sentiment, company bond spread | Scores 0.71, 0.63, 0.37 | **Do not pass** |
| B2 | Sahm rule, real-time figures | Since 1960: seven triggers near a recession, usually 2-3 months **after** it began, and one false alarm (2024) | A detector, not a forecast |
| B3 | Six famous share patterns after publication | Average fell from about 5.9% to 1.9% a year. None is reliably above zero, before costs | **None passes.** That is not proof they are gone: the error on each is 1.5-2.9 points |
| B4 | Industry momentum | 9.2% a year to 1999, 4.0% since (t = 1.1). A cost of 0.37% a trade would wipe it out | **Does not pass** since 2000 |
| B5 | Industry up over 100% in 2 years and 100 points ahead of the market | Since 1950, 37% then fell 40% or more within 2 years, against 10% normally (plausible range 24-50%). Middle result 11 points behind the market; the average was level | **Useful warning about crashes, not about timing** |
| B6 | Jump in a company's capital spending -> lower margin 2 years later | Correlation -0.05 | Clear in statistics, **too small to use**. Half to all of it may be depreciation |

**In a boom by rule B5 in October 2026:** computer hardware, up 147% in two years and 112 points ahead of the market. Gold miners were in one until August.

**Limits of the second set.** Permits and financial conditions use today's revised figures. There are only about nine US recessions since 1960. B6 drops about 12% of firms that vanish before the outcome year.
**Not tested:** raw 13F and insider-trade files, because www.sec.gov refuses automated visitors that give no contact address; and the credit gap, because the BIS data service was down.
