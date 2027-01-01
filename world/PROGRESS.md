# Sealed research: progress

File names and counts only. **Never write a finding here.** Rules: PLAN.md section 12, `protocol/world-research/RULES.md` and `BRIEF.md`.

## To resume in a new session

1. Read the three files above. If you are the coach, the H1 predictor, a test writer or grader, or the profile chat, stop here.
2. Find the first stage below that is not done. The log at the end shows which files are saved.
3. If `.claude/settings.json` already blocks `world/sealed/`, ask the owner before changing it.
4. Give agents only the brief and their item numbers. Tell the owner progress only.
5. Agents can be cut off by the account's 5-hour usage limit. Run about five at a time.

Hosts that open with curl: www.bls.gov (some pages), www.worldbank.org, openknowledge.worldbank.org, www.imf.org, www.wto.org, www.fao.org, www.ilo.org,
www.who.int, unstats.un.org, pubs.usgs.gov, www.itu.int, www.unesco.org, www.bis.org, ec.europa.eu (data service), pmc.ncbi.nlm.nih.gov (some pages), api.openalex.org,
eutils.ncbi.nlm.nih.gov, api.crossref.org, export.arxiv.org, api.worldbank.org, thedocs.worldbank.org, rplumber.ilo.org, www.wipo.int.

## Stages

| Stage | Files | State |
|---|---|---|
| 0. Rules committed | `protocol/world-research/` | done |
| A. 28 industry entries, challenged and answered | `sealed/entry-01.md` to `entry-28.md` | done |
| 1a. Niche list fixed | `niches/list.csv` | done |
| 1b. Scan and score every main niche, in batches of 7 by list order | `niches/scores/batch-NN.csv`, `seen-NN.csv` | done |
| 1b2. One common method for M1, M2, M4 (see "Evening out" in the rules) | `niches/matching.csv`, `scores/even-NN.csv` | done |
| 1c. Blind second scorer, 12 random niches | `niches/scores/second-NN.csv`, then `python code/niches.py compare` | done |
| 1d. Rank the scan, take the top 30 | `python code/niches.py rank` | done |
| 2. Study 30 in depth and score again (33 after a correction) | list and agent numbers in `niches/wave2.csv`; `niches/deep/NNN.md`, `scores/deep-NNN.csv`, then `rank --deep` | done |
| 3a. Attack the top 10, settle, rank again | groups in `niches/wave3.csv`; `niches/attack/NNN.md` | done, three rounds, 17 niches |
| 3b. Predictions for the final top 10 | groups in `niches/predict.csv`; `niches/predictions/NNN.csv` | done, 20 predictions |
| 4. Turn on the read block, open the pull request | `.claude/settings.json` | done |

## Log of saved niche files

| When (UTC) | File |
|---|---|
| 2026-12-31T13:09Z | list.csv |
| 2026-12-31T13:16Z | scores/batch-09.csv |
| 2026-12-31T13:16Z | scores/seen-09.csv |
| 2026-12-31T16:09Z | scores/batch-03.csv |
| 2026-12-31T16:09Z | scores/seen-03.csv |
| 2026-12-31T16:10Z | scores/batch-05.csv |
| 2026-12-31T16:10Z | scores/seen-05.csv |
| 2026-12-31T16:12Z | scores/batch-10.csv |
| 2026-12-31T16:12Z | scores/seen-10.csv |
| 2026-12-31T16:12Z | scores/batch-03.csv |
| 2026-12-31T16:12Z | scores/batch-04.csv |
| 2026-12-31T16:12Z | scores/seen-04.csv |
| 2026-12-31T16:13Z | scores/batch-04.csv |
| 2026-12-31T16:14Z | scores/batch-05.csv |
| 2026-12-31T16:14Z | scores/seen-05.csv |
| 2026-12-31T16:14Z | scores/batch-06.csv |
| 2026-12-31T16:14Z | scores/seen-06.csv |
| 2026-12-31T16:14Z | scores/batch-07.csv |
| 2026-12-31T16:14Z | scores/seen-07.csv |
| 2026-12-31T16:14Z | scores/batch-05.csv |
| 2026-12-31T16:14Z | scores/batch-06.csv |
| 2026-12-31T16:14Z | scores/batch-08.csv |
| 2026-12-31T16:14Z | scores/seen-08.csv |
| 2026-12-31T16:16Z | scores/batch-01.csv |
| 2026-12-31T16:16Z | scores/seen-01.csv |
| 2026-12-31T16:16Z | scores/batch-02.csv |
| 2026-12-31T16:16Z | scores/seen-02.csv |
| 2026-12-31T16:17Z | scores/batch-13.csv |
| 2026-12-31T16:17Z | scores/seen-13.csv |
| 2026-12-31T16:17Z | scores/batch-14.csv |
| 2026-12-31T16:17Z | scores/seen-14.csv |
| 2026-12-31T16:18Z | scores/batch-11.csv |
| 2026-12-31T16:18Z | scores/seen-11.csv |
| 2026-12-31T16:18Z | scores/batch-12.csv |
| 2026-12-31T16:18Z | scores/seen-12.csv |
| 2026-12-31T16:19Z | scores/batch-11.csv |
| 2026-12-31T16:19Z | scores/seen-11.csv |
| 2026-12-31T16:19Z | scores/batch-17.csv |
| 2026-12-31T16:19Z | scores/seen-17.csv |
| 2026-12-31T16:19Z | scores/batch-13.csv |
| 2026-12-31T16:19Z | scores/seen-13.csv |
| 2026-12-31T16:19Z | scores/batch-14.csv |
| 2026-12-31T16:19Z | scores/seen-14.csv |
| 2026-12-31T16:20Z | scores/batch-15.csv |
| 2026-12-31T16:20Z | scores/seen-15.csv |
| 2026-12-31T16:20Z | scores/batch-16.csv |
| 2026-12-31T16:20Z | scores/seen-16.csv |
| 2026-12-31T16:20Z | matching.csv |
| 2026-12-31T16:20Z | scores/batch-18.csv |
| 2026-12-31T16:20Z | scores/seen-18.csv |
| 2026-12-31T16:23Z | scores/even-01.csv |
| 2026-12-31T16:23Z | scores/even-02.csv |
| 2026-12-31T16:23Z | scores/second-01.csv |
| 2026-12-31T16:23Z | matching.csv |
| 2026-12-31T16:25Z | scores/second-02.csv |
| 2026-12-31T16:25Z | scores/second-02.csv |
| 2026-12-31T16:25Z | scores/second-02.csv |
| 2026-12-31T16:26Z | deep/010.md |
| 2026-12-31T16:26Z | scores/deep-010.csv |
| 2026-12-31T16:26Z | deep/045.md |
| 2026-12-31T16:26Z | scores/deep-045.csv |
| 2026-12-31T16:26Z | deep/007.md |
| 2026-12-31T16:26Z | scores/deep-007.csv |
| 2026-12-31T16:27Z | deep/045.md |
| 2026-12-31T16:27Z | scores/deep-045.csv |
| 2026-12-31T16:27Z | deep/007.md |
| 2026-12-31T16:27Z | deep/004.md |
| 2026-12-31T16:27Z | scores/deep-004.csv |
| 2026-12-31T16:27Z | deep/057.md |
| 2026-12-31T16:27Z | scores/deep-057.csv |
| 2026-12-31T16:28Z | deep/006.md |
| 2026-12-31T16:28Z | scores/deep-006.csv |
| 2026-12-31T16:28Z | deep/006.md |
| 2026-12-31T16:28Z | scores/deep-006.csv |
| 2026-12-31T16:29Z | deep/011.md |
| 2026-12-31T16:29Z | scores/deep-011.csv |
| 2026-12-31T16:29Z | deep/010.md |
| 2026-12-31T16:29Z | scores/deep-010.csv |
| 2026-12-31T16:29Z | deep/074.md |
| 2026-12-31T16:29Z | scores/deep-074.csv |
| 2026-12-31T16:29Z | deep/039.md |
| 2026-12-31T16:29Z | scores/deep-039.csv |
| 2026-12-31T16:29Z | deep/083.md |
| 2026-12-31T16:29Z | scores/deep-083.csv |
| 2026-12-31T16:30Z | deep/070.md |
| 2026-12-31T16:30Z | scores/deep-070.csv |
| 2026-12-31T16:31Z | deep/092.md |
| 2026-12-31T16:31Z | scores/deep-092.csv |
| 2026-12-31T16:31Z | deep/114.md |
| 2026-12-31T16:31Z | scores/deep-114.csv |
| 2026-12-31T16:31Z | deep/052.md |
| 2026-12-31T16:31Z | scores/deep-052.csv |
| 2026-12-31T16:31Z | deep/065.md |
| 2026-12-31T16:31Z | scores/deep-065.csv |
| 2026-12-31T16:31Z | deep/052.md |
| 2026-12-31T16:31Z | scores/deep-052.csv |
| 2026-12-31T16:31Z | deep/044.md |
| 2026-12-31T16:31Z | scores/deep-044.csv |
| 2026-12-31T16:31Z | deep/081.md |
| 2026-12-31T16:31Z | scores/deep-081.csv |
| 2026-12-31T16:32Z | deep/100.md |
| 2026-12-31T16:32Z | scores/deep-100.csv |
| 2026-12-31T16:33Z | deep/058.md |
| 2026-12-31T16:33Z | scores/deep-058.csv |
| 2026-12-31T16:34Z | deep/120.md |
| 2026-12-31T16:34Z | scores/deep-120.csv |
| 2026-12-31T16:34Z | deep/095.md |
| 2026-12-31T16:34Z | scores/deep-095.csv |
| 2026-12-31T21:20Z | deep/082.md |
| 2026-12-31T21:20Z | scores/deep-082.csv |
| 2026-12-31T21:20Z | deep/045.md |
| 2026-12-31T21:20Z | scores/deep-045.csv |
| 2026-12-31T21:20Z | deep/046.md |
| 2026-12-31T21:20Z | scores/deep-046.csv |
| 2026-12-31T21:20Z | deep/092.md |
| 2026-12-31T21:20Z | scores/deep-092.csv |
| 2026-12-31T21:20Z | deep/044.md |
| 2026-12-31T21:20Z | scores/deep-044.csv |
| 2026-12-31T21:20Z | deep/117.md |
| 2026-12-31T21:20Z | scores/deep-117.csv |
| 2026-12-31T21:21Z | deep/105.md |
| 2026-12-31T21:21Z | scores/deep-105.csv |
| 2026-12-31T21:21Z | deep/116.md |
| 2026-12-31T21:21Z | scores/deep-116.csv |
| 2026-12-31T21:21Z | deep/069.md |
| 2026-12-31T21:21Z | scores/deep-069.csv |
| 2026-12-31T21:23Z | deep/121.md |
| 2026-12-31T21:23Z | scores/deep-121.csv |
| 2026-12-31T21:24Z | deep/087.md |
| 2026-12-31T21:24Z | scores/deep-087.csv |
| 2026-12-31T21:25Z | deep/069.md |
| 2026-12-31T21:25Z | scores/deep-069.csv |
| 2026-12-31T21:25Z | deep/125.md |
| 2026-12-31T21:25Z | scores/deep-125.csv |
| 2026-12-31T21:25Z | deep/125.md |
| 2026-12-31T21:25Z | scores/deep-125.csv |
| 2026-12-31T21:27Z | scores/even-01.csv |
| 2026-12-31T21:27Z | scores/even-02.csv |
| 2026-12-31T21:27Z | scores/deep-057.csv |
| 2026-12-31T21:31Z | attack/069.md |
| 2026-12-31T21:31Z | attack/105.md |
| 2026-12-31T21:31Z | attack/121.md |
| 2026-12-31T21:31Z | attack/052.md |
| 2026-12-31T21:32Z | attack/114.md |
| 2026-12-31T21:33Z | deep/014.md |
| 2026-12-31T21:33Z | scores/deep-014.csv |
| 2026-12-31T21:33Z | deep/014.md |
| 2026-12-31T21:33Z | scores/deep-014.csv |
| 2026-12-31T21:33Z | attack/070.md |
| 2026-12-31T21:34Z | attack/057.md |
| 2026-12-31T21:34Z | attack/074.md |
| 2026-12-31T21:34Z | attack/116.md |
| 2026-12-31T21:34Z | attack/116.md |
| 2026-12-31T21:36Z | deep/017.md |
| 2026-12-31T21:36Z | scores/deep-017.csv |
| 2026-12-31T21:36Z | attack/004.md |
| 2026-12-31T21:37Z | attack/069.md |
| 2026-12-31T21:37Z | deep/069.md |
| 2026-12-31T21:37Z | scores/deep-069.csv |
| 2026-12-31T21:38Z | attack/057.md |
| 2026-12-31T21:38Z | deep/057.md |
| 2026-12-31T21:38Z | scores/deep-057.csv |
| 2026-12-31T21:38Z | attack/121.md |
| 2026-12-31T21:38Z | deep/121.md |
| 2026-12-31T21:38Z | scores/deep-121.csv |
| 2026-12-31T21:38Z | deep/057.md |
| 2026-12-31T21:38Z | attack/070.md |
| 2026-12-31T21:38Z | deep/070.md |
| 2026-12-31T21:38Z | scores/deep-070.csv |
| 2026-12-31T21:38Z | attack/105.md |
| 2026-12-31T21:38Z | deep/105.md |
| 2026-12-31T21:38Z | scores/deep-105.csv |
| 2026-12-31T21:39Z | attack/074.md |
| 2026-12-31T21:39Z | deep/074.md |
| 2026-12-31T21:39Z | scores/deep-074.csv |
| 2026-12-31T21:39Z | attack/052.md |
| 2026-12-31T21:39Z | deep/052.md |
| 2026-12-31T21:39Z | scores/deep-052.csv |
| 2026-12-31T21:40Z | attack/116.md |
| 2026-12-31T21:40Z | deep/116.md |
| 2026-12-31T21:40Z | scores/deep-116.csv |
| 2026-12-31T21:40Z | deep/079.md |
| 2026-12-31T21:40Z | scores/deep-079.csv |
| 2026-12-31T21:40Z | attack/116.md |
| 2026-12-31T21:40Z | deep/116.md |
| 2026-12-31T21:40Z | scores/deep-116.csv |
| 2026-12-31T21:40Z | attack/114.md |
| 2026-12-31T21:40Z | deep/114.md |
| 2026-12-31T21:40Z | scores/deep-114.csv |
| 2026-12-31T21:42Z | attack/004.md |
| 2026-12-31T21:42Z | deep/004.md |
| 2026-12-31T21:42Z | scores/deep-004.csv |
| 2026-12-31T21:46Z | attack/120.md |
| 2026-12-31T21:47Z | attack/058.md |
| 2026-12-31T21:47Z | attack/058.md |
| 2026-12-31T21:48Z | attack/045.md |
| 2026-12-31T21:49Z | attack/125.md |
| 2026-12-31T21:49Z | attack/120.md |
| 2026-12-31T21:50Z | attack/014.md |
| 2027-01-01T02:17Z | attack/058.md |
| 2027-01-01T02:17Z | deep/058.md |
| 2027-01-01T02:17Z | scores/deep-058.csv |
| 2027-01-01T02:19Z | attack/120.md |
| 2027-01-01T02:19Z | deep/120.md |
| 2027-01-01T02:19Z | scores/deep-120.csv |
| 2027-01-01T02:19Z | attack/045.md |
| 2027-01-01T02:19Z | deep/045.md |
| 2027-01-01T02:19Z | scores/deep-045.csv |
| 2027-01-01T02:19Z | attack/125.md |
| 2027-01-01T02:19Z | deep/125.md |
| 2027-01-01T02:19Z | scores/deep-125.csv |
| 2027-01-01T02:20Z | attack/014.md |
| 2027-01-01T02:20Z | deep/014.md |
| 2027-01-01T02:20Z | scores/deep-014.csv |
| 2027-01-01T02:20Z | attack/014.md |
| 2027-01-01T02:20Z | deep/014.md |
| 2027-01-01T02:20Z | scores/deep-014.csv |
| 2027-01-01T02:23Z | predictions/069.csv |
| 2027-01-01T02:23Z | predictions/004.csv |
| 2027-01-01T02:24Z | predictions/074.csv |
| 2027-01-01T02:24Z | predictions/121.csv |
| 2027-01-01T02:24Z | attack/065.md |
| 2027-01-01T02:25Z | predictions/105.csv |
| 2027-01-01T02:25Z | predictions/114.csv |
| 2027-01-01T02:26Z | attack/007.md |
| 2027-01-01T02:27Z | predictions/052.csv |
| 2027-01-01T02:27Z | predictions/057.csv |
| 2027-01-01T02:30Z | attack/065.md |
| 2027-01-01T02:30Z | deep/065.md |
| 2027-01-01T02:30Z | scores/deep-065.csv |
| 2027-01-01T02:30Z | attack/007.md |
| 2027-01-01T02:30Z | deep/007.md |
| 2027-01-01T02:30Z | scores/deep-007.csv |
| 2027-01-01T02:34Z | predictions/116.csv |
| 2027-01-01T02:34Z | predictions/007.csv |
