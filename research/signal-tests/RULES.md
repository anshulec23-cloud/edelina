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
None yet.
