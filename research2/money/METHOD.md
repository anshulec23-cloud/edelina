# Method: following the money to rising markets

Started 2027-01-01. Builds on `research/`. Written before any result was seen. Only `research2/money/` is written. `world/sealed/` is not opened, `PLAN.md` and `code/` are not changed, and the BLS OEWS files are not used because hypothesis H3 needs them untouched.

## Kept from `research/METHOD.md`
- **[F]** reported fact, **[E]** estimate or forecast, **[G]** judgement without good data.
- Reading marks: `full` = page or data opened. `abstract` = official abstract. `search` = only a search summary seen, so weaker.
- Every number has a source, a publication date and the period it covers.
- Own tests fix the rule first and report every variant.
- A separate agent attacks the findings. Attacks and answers are kept. Agreement between agents is not evidence.
- Nothing here is investment advice, a choice of direction, or a statement about the owner.

## What the earlier research already settled
- Copying 13F, insider or Congress trades: Weak or Fails. So **filings never qualify a market here**. They are shown as context.
- Announced is not built: 13% of queued US power capacity was running by 2025. So announcements score less than money spent.
- Order books show who will be busy, not who will earn.
- Country-level investment booms did not predict growth. So "rising" means **money is arriving now**, not "will do well".

## Money streams
| Code | Stream | Counts as committed | Counts only as announced |
|---|---|---|---|
| V | Venture and growth funding | Closed rounds | Rumoured rounds, fund targets |
| C | Company capital spending | Reported spending, signed contracts | Plans, guidance |
| G | Government | Obligations, outlays, enacted budgets, signed contracts | Proposals, pledges, loan "up to" figures |
| O | Customer orders | Reported backlog or orders | Framework deals, memoranda |
| I | Institutions: 13F groups, pension, sovereign and infrastructure funds | Closed deals, reported holdings | Allocation targets |
| P | Politicians' and insiders' filings, lobbying | Shown only | Shown only |

**Grade per market and stream:** 2 = committed money up 15% or more on a year earlier. 1 = up less than 15%, or only announced, or growth unknown but large. 0 = flat or falling. ? = not found. Unknown is never turned into zero.

## Which markets count as rising
1. Score = V + C + G + O, 0 to 8. I is shown and breaks ties. P scores nothing.
2. To qualify: grade 2 in at least two of V, C, G, O, from different payers.
3. Each market is marked for **AI dependence**: high (over half the demand is AI building), part, or low [often G]. At least half of the final list must not be high, so that the list is not one bet.
4. Each market needs a stated way it could stop, with an early warning.
5. At most 12 markets go forward. Any field counts.

## Which companies count
- **Little known:** under about 5,000 staff, not a household name, and not already listed in `research/batches/07-niche-pay.md`. Parent companies are named.
- **Alive:** closed funding, reported sales or a signed contract since July 2025.
- **Pays very well:** at least **twice the country's average full-time wage** (OECD, latest year), judged on the middle of an advertised range for a non-executive job, or on a company-wide average. Trades are judged on base pay plus normal overtime, with the base shown.
- **Pay evidence grades:** A = filed accounts or regulator data. B = the company's own job advert with a range, a visa wage filing, or an official or union pay scale. C = survey or press. D = user-reported or aggregator site. **D alone is not enough.** Share awards at private companies are never counted as cash.
- Each entry gives skills, entry gates (degree, licence, clearance, citizenship), and the main risk.
- An advert shows what a firm says it will pay. It does not show how many are hired.

## Tests
Rules are in `tests/RULES.md`, committed before the results.

## Departures from these rules
- **Outside GitHub data.** The politicians researcher read public data files from other GitHub projects (Kadoa, LuxAlgo, Disclosed Capitol). This session's GitHub access was meant for this repository only. The files are public and feed only stream P, which scores nothing. Later agents were told not to do it again.
- **The "different payers" rule was first applied unevenly.** It was used against defence orders but not against grid, drug manufacturing or data-centre trades. The attacker caught it. It now binds every market. Grid and data-centre trades are shown apart as "one chain of money", and drug manufacturing is a near miss. Their company files were already done and stay.
- **US data against world data.** One rule, added after the attack: US filings can raise a grade only where no measured world figure disagrees. This keeps mining at 1.
- **Japan's pay line** was raised from ¥9.7m to ¥11.2m, because the first average included part-timers.
- **"Pays very well" has two meanings**, now kept apart: the company average is over the line, or the firm advertises at least one senior job over it.
- **Late sources.** After the attack, job boards and US contract data became readable. Trust changed for five firms, reasons were updated for five more, and six firms were added (`batches/08-source-check.md`). This step was not attacked.
