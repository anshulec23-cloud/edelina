# How this research was done

Started 2027-01-01. Only files in `research/` were written. `world/sealed/` was not opened. `PLAN.md` and `code/` were not changed.

## Labels
- **[F] Fact**: a dated source reports it as having happened. It can still be wrong or revised.
- **[E] Estimate**: a number someone calculated or forecast, with its range and assumptions. Forecasts are never facts.
- **[G] Guess**: judgement without good data. It says what would change it.

## How each source was read
- `full`: the page or data file was opened.
- `abstract`: the official abstract was read through OpenAlex, not the paper.
- `search`: only a search summary was seen. Treat as weaker. A number seen this way is not called checked.

## Verdicts on signals
- **Works**: predicted out of sample, after costs where trading is involved, in more than one study or period.
- **Weak**: a real but small, decayed or unstable effect.
- **Fails**: tested and did not predict.
- **Untested**: no adequate test found or run. Not the same as "fails".

## Rules
1. Every number has a source, a publication date and the period it describes.
2. Every signal is judged on what it predicted, over what horizon, against a simple rival such as "no change" or the long-run average.
3. Own tests fix the rule before looking at the result, report every variant run, and count them.
4. The BLS OEWS wage and employment files are not used, because hypothesis H3 in PLAN.md needs them untouched.
5. Nothing here is personal investment advice.
6. A separate agent attacks the findings, and both attacks and answers are kept in `attack/`.
