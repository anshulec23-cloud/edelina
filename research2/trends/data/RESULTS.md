# Results of the scans and tests

Rules were fixed first in `RULES.md`. Run on 1 January 2027. Raw output: the `*_output.txt` files.

## Tests

| Test | All articles | Vetted journals only (added later) | Verdict |
|---|---|---|---|
| **R1** Does a topic's two-year growth carry on? | Mean rank correlation 0.317; positive in 9 of 9 windows (0.125 to 0.422) | 0.371; 9 of 9 (0.319 to 0.443) | **Pass** |
| **R2** Do small topics whose share rose 50% in two years grow another 25% in three? | 69% did (468 of 678), against 13% of all small topics | 74% (362 of 492), against 11% | **Pass** |
| **R3** Does speeding up add anything beyond R1? | -0.015 | 0.007 | **Fail.** No |
| **R4** Do winning job sectors keep winning? | 0.169 on average, but positive in only 71% of 24 country-years. 75% was needed | not applicable | **Fail**, narrowly |

**Why the second column exists.** OpenAlex rebuilt its index in November 2025 and the first list was full of self-uploads. The check was chosen after seeing the first results, so it could only weaken them. It did not.

**Cautions.**
- **Hindsight.** OpenAlex drew up its topic list around 2023-24 [from memory, not looked up]. A small field that fizzled may never have got its own topic. That flatters R1 and R2, and I could not measure by how much.
- Windows overlap and the same topics come back, so 492 breakouts are far fewer independent cases.
- This is about counts of papers. It says nothing about money, jobs or usefulness.

## One more check, not planned in advance
**Patents.** Across 35 fields, growth in 2014-2019 and in 2019-2024 had a rank correlation of 0.27 (p = 0.11), so luck could explain it. Five of the nine fastest fields still beat the middle field later. Source: `patents_wipo.csv`, from WIPO's 2026 report.

**EU imports.** After a country's share of an EU consumer import jumped 3 points, it rose again the next year 54% of the time (144 cases), against 47% without a jump. It stayed above the old level 94% of the time. Jumps stick but do not predict more growth.

## Scans

**S1, topics rising in vetted journals in both 2023-25 and 2024-26** (`topics_core.csv`). About half of the top 40 are AI. The rest include:

| Topic | 2023 | 2026 (incomplete) |
|---|---|---|
| Obesity drugs | 331 | 897 |
| Satellite communication | 575 | 1,574 |
| PFAS, "forever chemicals" | 1,394 | 3,163 |
| Storing CO2 underground | 1,047 | 2,231 |
| Battery management | 3,292 | 6,450 |
| Robot handling and learning | 1,110 | 2,242 |
| Frailty in older adults | 1,604 | 3,062 |

All vetted articles rose about a quarter over the same years, so part of each rise is general growth. AI in education went from 1,100 to 8,050. In *all* articles it went from 3,725 to 42,800, which shows how much bigger the unvetted boom is.

**S2, rising title phrases.** Mostly general AI terms. Also "steatotic liver disease", which is a new name for an old illness, and phrases from single countries or databases.

**S3, job adverts in six countries.** Engineers of physical things lead. Data, marketing and insurance lag. See finding G6.

**S4, new GitHub projects.** 57.5m in 2025, 97.4m in 2026. Projects matching "lean4" rose tenfold as a share, but only about 2.7 times among those with five or more stars. Automated accounts make raw counts close to useless.
