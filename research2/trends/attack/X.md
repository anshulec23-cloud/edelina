# Attack on X-own-data.md
Checked 2027-01-01 by an agent that did none of the original work.

## X1. Home-made theory papers are flooding open archives: stands with corrections, grade B
- **Numbers:** All OpenAlex counts re-run and confirmed (1,214 / 2,741 / 10,611; Zenodo 7,045; 475,027 Zenodo "articles" in 2026). A fresh random 200: 192 had one author, 16 listed an institution. But the size of the jump is mostly **an indexing change**. Zenodo relativity "articles" went from 15 in October 2025 to 400 in November 2025, then stayed at 420-650 a month all through 2026 (days 1-28 of each month). All Zenodo "articles" jumped in that same month, 4,634 to 20,926, and so did dentistry, 70 to 192. OpenAlex made its rebuilt version ("Walden", adding DataCite and repository records) the default on about 1-4 November 2025 ([user-group post](https://groups.google.com/g/openalex-users/c/-1_wU8yQXGk), [launch post](https://blog.openalex.org/walden-rewrite-launch/), search summary). Most older Zenodo records sit in an add-on set that default counts leave out.
- **The fix, and why it survives:** with `include_xpac=true`, which puts the add-on records back, Zenodo items of all types are:

| Zenodo items, all types | 2023 | 2024 | 2025 | 2026 | 2024 to 2026 |
|---|---|---|---|---|---|
| Relativity topic T11960 | 255 | 488 | 9,835 | 27,695 | 57 times |
| T12516 (file calls it "number theory") | 53 | 87 | 3,669 | 14,252 | 164 times |
| Philosophy T10258 | 120 | 203 | 4,673 | 11,973 | 59 times |
| Dentistry (a field amateurs rarely write in) | 1,030 | 1,106 | 2,233 | 4,852 | 4.4 times |
| All of Zenodo | 354,306 | 482,384 | 706,348 | 1,629,840 | 3.4 times |

  So the flood is real, far beyond Zenodo's own growth. It started in **2025**, not 2026. Relativity items a month: 17 (March 2024), 353 (March 2025), 1,290 (October 2025), 2,129 (March 2026), 2,894 (December 2026). Growth is slowing: about double in the last 13 months.
- **Old news?** The general AI-paper flood is widely covered (arXiv limits, Science, Semafor, [Fast Company](https://fastcompany.com/91648535/ai-overwhelming-arxiv-academic-publishing), 2026). A 2026 preprint found 1,655 fake-journal records on Zenodo ([2606.02184](https://arxiv.org/pdf/2606.02184), search summary). I found no earlier count of amateur theory papers on Zenodo, and nothing from OpenAlex about them.
- **Strongest case against:** (1) T12516 is **not number theory**. OpenAlex calls it "Advanced Mathematical Theories and Applications" and describes it as E-Infinity theory, golden ratio and fractal physics, a fringe topic. (2) "Outnumber journal articles in some fields" holds only for such magnet topics. In cosmology Zenodo is 46% of 2026 "articles" (5,506 of 12,031); in black-hole theory 18% (1,098 of 6,114); in all physics 18% (38,675 of 211,563). (3) A few people produce much of it: the 20 most prolific names account for about 10% of the 2026 relativity items, the top 200 for about 31%. (4) `type:article` is a shaky label: most of these items (16,007) are filed as preprints, and OpenAlex re-typed about 10% of its catalogue in July 2026 ([post](https://blog.openalex.org/?p=4002), search summary).
- **Prediction:** my chance 65%. The share has held near 66% since the index change, and uploads are still rising. Against: 18 months in which OpenAlex could filter or re-type them. The "39% in 2025" basis is not valid, because ten of those twelve months were missing. The void clause is too loose, since type rules already changed once. Say "void only if topic T11960 or the type `article` no longer exists".
- **Must change:** (a) replace the 2024-to-2026 article jump with the add-on counts above; (b) say the November 2025 step is an OpenAlex change; (c) rename "number theory"; (d) "in some fields" becomes "in a few fringe-heavy topics"; (e) date the start to 2025; (f) fix the test's basis and void clause. "Databases count them as science" is fair: no filter was found.

## Worst problems in this file
- The headline series mixes two versions of the database. About all of the apparent 2025-to-2026 jump in `type:article` on Zenodo comes from the November 2025 switch.
- "Number theory" is a wrong label for a fringe-physics topic.
- The rival explanation was named but not tested. The test takes one extra setting, and the finding passes it.
- **For the whole project:** any OpenAlex count that compares 2024 or earlier with 2026 has the same break unless the add-on set is included or repositories are left out.
