# Change log

No version is frozen yet. PLAN.md is still the version 0.1 draft.

## 2026-12-31

Requested by the owner; made by Claude Opus 5.6.

- PLAN.md section 10, Builder heading: Opus 5.5 changed to Opus 5.6.
- Sonnet 5.5 to 5.6 was also requested, but PLAN.md does not mention Sonnet, so nothing changed.
- Added the section 9 folders, log templates, `code/scoring.py` with tests, and `protocol/AMBIGUITIES.md`.
- `backtest.py` was already in `code/` and is unchanged.
- No data collected and no stage started.

## 2026-12-31, H1 pass rule

Approved by the owner; made by Claude Opus 5.6. No data existed, so no result influenced this.

- PLAN.md section 3, H1. Before: at least 10% lower error than "reusing the last score in that skill".
  After: at least 10% lower than the section 4 Beta estimate made from the same earlier data, and a
  paired sign-flip test with p < 0.05.
- One-sided was Claude's choice; the owner has not confirmed it (AMBIGUITIES.md, item 1).
- `code/scoring.py` and its tests follow the new rule. The last-score comparison is removed.
- H2 and H3 are unchanged. New wording is drafted for them outside the repository, not applied.
- The backtest must not be run on real data before the freeze (owner's instruction).
