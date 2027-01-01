# Test results

Run 2027-01-01 on raw SEC data (`full`). Rules in `RULES.md` were committed first. Scripts: `fetch_frames.py`, `fetch_companies.py`, `fetch_extra_tags.py`, then `capex_test.py`, `capex_2026.py`, `sales_2026.py`, `firms_2026.py`.

## Does company spending point to industries whose sales later grow?
**Not shown.** About 90-110 US industries a year, signal years 2012 to 2023. The number is a rank correlation: 0 is no link, 1 is perfect.

| # | Signal | Even years | Odd years | 2012-17 | 2018-23 | Verdict |
|---|---|---|---|---|---|---|
| K1 | Capex growth over two years | +0.03 (p 0.59) | +0.07 (p 0.50) | +0.17 | -0.06 | **Not shown** |
| K2 | Capex growth beyond what sales growth explains | +0.08 (p 0.06) | +0.02 (p 0.82) | +0.11 | -0.02 | **Not shown** |
| K3 | Sales growth over two years | -0.05 (p 0.60) | +0.11 (p 0.32) | +0.16 | -0.10 | **Not shown** |
| K4 | K1 with the middle firm instead of totals | 0.00 (p 0.98) | +0.13 (p 0.19) | +0.16 | -0.03 | **Not shown** |
| K4b | K4 beyond sales growth (extra variant) | +0.03 (p 0.52) | +0.05 (p 0.49) | +0.07 | +0.01 | **Not shown** |

**What this means.** A jump in an industry's capital spending says money is arriving now. It did not tell you which industries would grow faster over the next two years.

**What it does not mean.** It does not prove there is no link. With six windows a set, the 95% range for K1 runs from -0.12 to +0.18 (even) and -0.18 to +0.31 (odd), so a modest link could hide. The pandemic falls inside four of the twelve windows. Firms that died or stopped filing are left out. Sales are in current dollars, so price swings in oil and metals count as growth. It covers US-listed firms only.

**Check with five more capex tags** (`capex_test_output_extra_tags.txt`): every verdict is the same. K1 is +0.04 and +0.07, K2 is +0.09 (p 0.07) and +0.01. The base run in `capex_test_output.txt` used 5,070 firms. A rerun now uses 5,121, because the fix added company records, and figures move by 0.01 or less in the averages.

## D1. Where US capex rose in the first nine months of 2026
Same firms, latest year-to-date period in both years. 1,384 firms outside finance. **Corrected on 2027-01-01:** the first version missed firms that file capex under other tags, such as Eli Lilly and many oil producers. The capex researcher caught it.

| Group | 2025 | 2026 | Change |
|---|---|---|---|
| All | $829bn | $1,167bn | **+41%** |
| Without Amazon, Alphabet, Microsoft, Meta, Oracle | $585bn | $678bn | **+16%** |
| The middle firm | | | **+7%** |

Microsoft and Oracle have odd year-ends, so their year-to-date covers one quarter. The change is like for like; the dollar total is not a full nine months for them.

| Rising, and not just one firm | Total | Without the largest firm | Middle firm |
|---|---|---|---|
| Circuit boards and contract electronics | +106% | +50% | +48% |
| Metal mining (5 firms) | +77% | +97% | +98% |
| Aircraft (5 firms, several start-ups) | +63% | +202% | +227% |
| Guidance and navigation systems | +23% | +55% | +33% |
| Medical laboratories | +23% | +28% | +22% |
| Heavy civil construction | +32% | +30% | +28% |
| Electric and gas utilities | +22% | +22% | +25% |
| Gas pipelines | +22% | +19% | +31% |
| Electric utilities | +15% | +15% | +21% |
| Chips | +38% | +17% | +23% |

| Falling | Total | Middle firm |
|---|---|---|
| Long-distance trucking | -29% | -34% |
| Steel | -25% | -17% |
| Organic chemicals | -23% | -9% |
| Plastics | -22% | -7% |
| Cosmetics | -14% | -23% |
| Clothing makers | -15% | -13% |
| Hotels | -9% | -15% |

**Drug makers:** +17% in total, but only +3% without the largest firm (Eli Lilly), and the middle firm is down 1%. That is one company's building wave.

Industries with under five usable firms are not shown, which hides electrical contractors. Single firms there rose fast: Comfort Systems from $89m to $499m, Quanta from $416m to $719m, IES from $47m to $123m. See `capex_2026_firms.csv`. Firms at the top of any such list are partly there by chance or from a tiny base.

## D2. Whose sales are growing now (added later, description only)
Third quarter of 2026 against 2025, middle firm: oil refining +57%, missiles and space +54% (6 firms), storage devices +53%, chip-making and special machinery +37%, electronic components +34%, pipeline and power-line builders +30%, shipbuilding +30%, aircraft parts +29%, chips +27%, medical laboratories +19%. Refining and pipelines mostly reflect oil and gas prices [G]. Full table: `sales_2026q3.csv`.
