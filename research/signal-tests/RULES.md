# Own signal tests: rules written before any result was seen (2027-01-01)

Only file headers, date ranges and column names had been looked at when this was committed.

## Data opened
- Shiller US monthly stock data, 1871 to December 2026 (github.com/datasets/s-and-p-500). **Prices are monthly averages**, which creates false short-term momentum.
- World Bank commodity prices, monthly averages ("Pink Sheet").
- World Bank country data: growth of GDP per person, investment share, private credit share, foreign direct investment share. Aggregates (regions, income groups) are removed.
- OpenAlex: counts of articles by research subfield and year.

## Common rules
- Country tests use non-overlapping windows. In each window, countries are ranked by the signal and by the later outcome, and the rank correlation is taken. The test is on the mean of the window correlations (t-test across windows).
- Market tests compare a forecast made only from past data with the average of past data ("out-of-sample R2", above zero means better than the average).
- **Verdict.** "Predicts" needs p < 0.05, the same sign in the first and second half of the sample, and for market tests an out-of-sample R2 above zero in both halves. With about 12 tests, one in 20 would pass by luck, so results with p < 0.004 (0.05/12) are marked strong.
- Every test below is reported, whatever it shows. Later changes are listed under "Changes".

## Tests
| # | Signal | Predicts what | Rule |
|---|---|---|---|
| T1 | US share valuation (CAPE) | Next 12-month real total return | Regress on log CAPE, expanding window, first forecast 1927-01 |
| T2 | Same | Next 10-year real total return | Same; only returns already finished are used to fit |
| T3 | Earnings yield minus 10-year yield ("Fed model") | Next 12-month real total return | Same as T1 |
| T4 | Price above its 10-month average | Next month's return, above 10-year yield/12 | Skip one month after the signal to reduce the averaging problem. Compare Sharpe ratio with always holding, 1927 on |
| T5 | Commodity price rise over 12 months | Price change over the next 12 months | Each January, rank all commodities with data; one window a year, 1961 on |
| T6 | Commodity price rise over 36 months | Price change over the next 36 months | Non-overlapping 3-year windows |
| T7 | Oil price up over 50% in a calendar year's average | World growth per person next year, compared with other years | Report counts; no p-value if under 10 events |
| T8 | 3-year rise in private credit as a share of GDP | Growth per person over the next 3 years | Country test |
| T9 | 3-year rise in investment as a share of GDP | Same | Country test |
| T10 | Average foreign direct investment share over 3 years | Same | Country test |
| T11 | Growth over the past 5 years | Growth over the next 5 years | Country test, 5-year windows |
| T12 | Growth in papers in a research subfield over 4 years | Growth over the next 4 years | Windows 2004-08-12, 2008-12-16, 2012-16-20, 2016-20-24 |

## Changes
**2027-01-01, after T1-T12 were seen.** Six of twelve passed, which looked too easy. These harder checks were written down before they were run. They were chosen after seeing T1-T12, so they can only weaken a result, never add one.

| # | Check | Why |
|---|---|---|
| F1 | T5 and T6 with the outcome starting one month after the signal ends | The signal and the outcome share one price, so an error in that price alone would look like a reversal |
| F2 | T9 and T10 after removing what the past 3 years of growth already explain | The rival is simply "fast growers keep growing" |
| F3 | T10 without countries where foreign investment is above 15% of GDP | Financial centres have huge flows that are not factories |
| F4 | T12 with a 4-year gap between signal and outcome | Shared year counts, and how long a hot field stays hot |
| F5 | T11 split into the past 30 years only | Whether growth still persists |

The regressions in T1-T3 were also rewritten to run faster, with the same formula. The results were checked to be identical.

# Second set (batch 6b): rules written before any result was seen (2027-01-01)

Data: FRED (US Federal Reserve), Ken French's data library (US shares to October 2026), and the SEC's company-facts service. Only headers, first rows and last rows had been looked at.
**Not possible:** raw 13F and insider-trade files. www.sec.gov refuses automated visitors that do not declare a contact address, and none was given. The BIS data service returned errors, so the credit gap is not tested either.

| # | Signal | Predicts what | Rule |
|---|---|---|---|
| B1 | Yield curve (10-year minus 3-month), new jobless claims (12-month change), building permits (12-month change), Baa bond spread over the 10-year, financial conditions index (NFCI), consumer sentiment (12-month change) | A US recession month within the next 12 months | Only months that are not already in recession. Score: AUC (0.5 is a coin toss, 1 is perfect) on all data and each half. Forecast: logistic model refitted each month on labels at least 12 months old, first forecast after 15 years, against the past average. 90% range from resampling 5-year blocks |
| B2 | Real-time Sahm reading at 0.50 or more | That a recession has started | List every first trigger (after 12 clear months) and the gap to the nearest recession start |
| B3 | Six published share patterns: small size, cheap price, momentum, high profit, low investment, one-month reversal | Same pattern's later return | Average monthly return and t-value before and after the year of the best-known paper: size 1981, reversal 1990, price 1992, momentum 1993, investment 2008, profit 2013. No costs |
| B4 | Industry momentum, 49 US industries | Next month's return | Past 12 months skipping the last; best 10 minus worst 10; split at 1999. Also report the trading cost that wipes it out |
| B5 | An industry up over 100% in 2 years, and over 100 points ahead of the market | Next 2 years | Share of cases with a fall of 40% or more from any point within 24 months, and return against the market, compared with all industry-months. Count a case once per industry per 24 months |
| B6 | A company's jump in capital spending as a share of sales | Change in operating margin over the next 2 years | SEC company facts, sales of at least $500m, signal years 2011 to 2023. Yearly rank correlation after removing the starting margin and that year's sales growth |

**Verdict.** B1 "predicts" if the lower end of the AUC range is above 0.5, both halves are above 0.6, and the forecast beats the past average. B3 and B4 "predict" if the return after publication has t above 2. B6 uses the same rule as the country tests. B2 and B5 are descriptions.
