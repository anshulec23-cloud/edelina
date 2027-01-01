# Attack on signal tests B1-B6

Checked 2027-01-01. Numbers are my own reruns on the same data; [G] marks judgement. The code reruns identically and I found no bug that changes a printed number.

## Major

**BB1. Financial conditions (NFCI) should not be "Predicts".**
- The AUC of 0.78 uses the raw index with full hindsight. The month-by-month forecasts score 0.51 overall, and 0.30 in the second half. A coin toss scores 0.50. (Its odds still beat the average by 6%.)
- Its old values are re-estimated using later data [from memory].
- Fix: "**Meets the written rule, but not useful.** Its step-by-step forecasts ranked months no better than chance."

**BB2. The yield curve passes the rule, but "Predicts" needs a warning.** Skill means improvement on the past average.

| Check | AUC | Skill |
|---|---|---|
| As printed | 0.87 | +25% |
| Drop any one recession | 0.86-0.88 | +18% to +26% |
| 18-month dating delay (labels 30 months old) | same | +22% |
| Same delay, from 1998 | - | -24% |
| Data from 1960 / 1965 / 1968 | 0.89 (1960) | +21% / +12% / +5% |
| Data from 1970 / 1975 | 0.90 (1970) | **-10% / -19%** |
| From 1998, without 2022-25 | - | +46% |

- It survives losing any recession and the dating delay. It fails if the data starts in 1970 or later.
- One false alarm explains the post-1998 failure: it gave up to a 99% chance in 2023-24.
- Fix: "**Predicts by our rule, with one large recent miss.** It ranks risky months well, but its stated odds have been worse than the plain average since 1998." Add: "At November's spread of +0.85 points, the fitted chance is about 16%, the same as the long-run average."

**BB3. B6 may be mostly accounting.**
- Margins are measured after depreciation, so capex lowers them automatically.
- Adding back straight-line depreciation on the *jump* alone changes the correlation from -0.053 to +0.014 (5-year asset life), -0.018 (10 years) or -0.029 (15 years).
- Even unadjusted, it explains about 0.3% of the differences between firms.
- Changing revenue tags, overlapping windows and extreme margins do not explain it (-0.047 to -0.057).
- Fix: "**Statistically clear, too small to use.** Roughly half to all of it could be depreciation."

**BB4. Do not quote 40% as the odds for computer hardware.** That covers *first* boom months since 1926. Hardware is in its sixth, and ended October 17% below its June peak.

| Comparable cases since 1950 | Fell 40% within 24 months |
|---|---|
| All industry-months | 10% |
| First month of a boom (82 cases) | 37% |
| Any boom month (538, heavily overlapping) | 48%; 45% averaged by industry and year |
| Boom in at least 5 of the last 6 months | 54% |
| Same, already 10%+ below peak, counting the earlier peak | 68%; 61% averaged |
| Random draws at hardware's current volatility | 36% |
| Hardware's own past booms, since 1926 | 2 of 2: too few to use |

- My estimate [G]: **45% (range 30-60%)** for a 40% fall from a peak reached at or after end-October 2026.
- **55%** if June's peak counts, because only a further 28% fall is needed.
- Fix: state which peak counts. By the written rule, the case began in May 2026 and its window ends in May 2028.

## Minor

- **BB5. B5 is clustered, but not driven by a few years.**
  - Without the three worst years (1968, 1980, 1999) it is 27% against 9%. Averaged by year it is 30%.
  - Resampling three-year blocks gives a range of 24-50%, and an excess of 17 to 38 points.
  - Since 2010 it is weaker: 21% against 7%, 24 cases.
  - Fix: quote "37% against 10% since 1950, plausible range 24-50%".
- **BB6. Building permits lean on 2008.** Without it, skill falls from +10% to +3%. With data from 1970 it is -1%. Fix: "Predicts, weakly."
- **BB7. B2 prints 2024-07 as "52 months after" a recession start.** It is a false alarm. Fix: "no recession dated".
- **BB8. B3: "Does not pass" is not "gone".**
  - Of 21 cut-off years tried, only value from 1981 on (t = 2.1) passes. Over the last 10 years, all six have t below 1.
  - But the error on each later average is 1.5-2.9 points a year. Only reversal's drop is itself statistically clear (t = 3.4).
  - Fix: "All six were smaller after publication. None is reliably above zero before costs, and the data cannot rule out modest returns."
- **BB9. B4, B5 and B6 print no verdict.** Fix: B4 "Does not pass since 2000 (t = 1.1)". B5 "Description". B6 as in BB3.
- **BB10. B6 drops about 12% of firms** that vanish before the outcome year. Fix: disclose it.

## Checks that passed

| Check | Result |
|---|---|
| Training labels old enough | Yes, 12 months |
| B4 uses only past returns, skips a month | Yes |
| B4 later periods | 2010 on: t = 1.7. 2016 on: t = 0.7 |
| Rules before results | Yes, committed 11:13:27. |

**Not tested:** unrevised data, and actual company depreciation.
