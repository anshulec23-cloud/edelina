# Test rules, written before any result was seen (2027-01-01)

**Question.** If you follow company capital spending, do you find industries whose sales later grow? This checks the main idea behind the whole folder.

**Data.** SEC "frames" service (data.sec.gov): every filer's yearly capital spending and revenue, calendar years 2010-2025, and 2026 quarters. Industry = the SIC code in the SEC's company record. Only one header and the file size had been looked at.

**Build**
- Capex tag: PaymentsToAcquirePropertyPlantAndEquipment; if missing, PaymentsToAcquireProductiveAssets.
- Revenue tag: RevenueFromContractWithCustomerExcludingAssessedTax; if missing, Revenues; then SalesRevenueNet.
- Firms with revenue of at least $50m in the base year. Industry = 3-digit SIC with at least 5 such firms. Banks, insurers, funds and blank-cheque firms (SIC 6000-6799) are left out.
- Growth is measured on the **same firms in both years** of each comparison, so entry and tag gaps do not create growth. This leaves out firms that died, which flatters all industries.

| # | Signal at year t | Outcome | Rival |
|---|---|---|---|
| K1 | Industry capex growth, t-2 to t | Industry revenue growth, t to t+2 | No link |
| K2 | Same, after removing what revenue growth t-2 to t explains | Same | "Fast growers keep growing" |
| K3 | Industry revenue growth t-2 to t | Same | No link |
| K4 | K1 on industry medians of firm growth instead of totals | Median firm growth | Giant firms drive totals |

Each year gives one rank correlation across industries. Signal years 2012-2023. Windows overlap, so the main test uses every second year, both the even and the odd set. **Predicts** = mean above zero with p < 0.05 in both sets, and positive in both halves. Anything else is "not shown".

**Description, not a test (D1).** Which industries' capex rose most in the first three quarters of 2026 against the same quarters of 2025, same firms, with and without Amazon, Alphabet, Microsoft, Meta and Oracle. Also with the largest firm in each industry removed.
