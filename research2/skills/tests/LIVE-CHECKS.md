# Live checks, 2 January 2027

Done after the attack, once the owner allowed the sites. Read directly from the sites, so stronger than a search summary. One run each.

## 1. Codeforces: how rare is each level? [F]
Source: the site's official public data service. Code: `codeforces_levels.py`.

| | Rated in the last month or so (43,455 people) | Everyone ever rated (1,007,806) |
|---|---|---|
| Rating 1900 or more today | 2.95% | 2.92% |
| Ever reached 1900 | 4.55% | 3.74% |
| Rating 2400 or more today | 0.38% | 0.28% |
| Ever reached 2400 | 0.70% | 0.37% |
| Middle rating today | 1007 | 997 |

- **Both levels are about half as common as the 2024 post said** (6% and 0.8%). The groups may be counted differently, so this is not proof that it got harder.
- Many people enter once or twice and leave. Among people who train for years, the share is higher. It is not known here.
- Two accounts have ever reached 4000: jiangly (4039) and tourist (4009).

## 2. Kaggle: how many reach the top rank? [F]
Source: the public rankings page, viewed once. **414** competition grandmasters, 2,413 masters, 12,904 experts. Earlier counts ran from 362 to 612; use 414.

## 3. Hacker News: what happens to "look what I made" posts? [F]
Source: the site's search service, tag `show_hn`, full calendar months. Code: `show_hn_counts.py`.

| Month | Posts | 10+ points | 100+ points |
|---|---|---|---|
| Nov 2022 | 950 | 215 (22.6%) | 61 (6.4%) |
| Nov 2024 | 1,524 | 211 (13.8%) | 69 (4.5%) |
| Mar 2026 | 5,435 | 357 (6.6%) | 72 (1.3%) |
| Jul 2026 | 4,195 | 398 (9.5%) | 71 (1.7%) |
| Nov 2026 | 4,456 | 286 (6.4%) | 75 (1.7%) |

- **Posts rose almost five times in four years. The number that got real attention hardly moved.** So the chance for any one post fell from about 1 in 16 to 1 in 60.
- AI-made projects are the likely cause [G]. This data cannot show it.
- Points are not jobs. Most posts are software, and the five months were chosen by hand.

## 4. YouTube search suggestions: do people look for it?
Source: the suggestion service behind the search box. Raw lists: `youtube_suggestions_2027-01-02.json`. Code: `youtube_suggestions.py`. Rule fixed earlier: at least 4 suggestions on the topic.

| Result | Topics (number on topic, coded by hand) |
|---|---|
| **Pass** | Chip verification 10, chip timing 10, GPU programming 10, compilers 8, tests of AI models 10, quant maths 10, grid protection 10, power electronics 10, motor control 10, antenna measurement 10, measurement uncertainty 10, insurance risk 6, lab biology 10, factory controllers 10 |
| **Fail** | Ship officer oral exam 0, replicating papers 0, medical device submission 3, grid protection in Hindi 2 |
| Controls | All six pass with 10 |

- **The four that fail cannot be called "unmet" under the fixed rules.** Three of them may have failed because the typed words were narrow. The stem for two was made narrower after the attack.
- **This test separates little.** 14 of 18 pass, and so does every crowded control. A full list shows people type the words. It does not show how many.
- "In Hindi", "in Tamil", "in Telugu" or "nptel" (Indian university lectures) appears in the list for 8 of the 17 English-language candidates. That hints at demand from India [G]. The Hindi topic itself failed, so the hint is weak.

## 5. YouTube results and channels: NOT run
YouTube's rules for automated visitors (`robots.txt`) forbid the two pages the test needs: search results and channel feeds. The owner had allowed the connection, but the site had not. The test's own rule says to stop if YouTube refuses, so nothing was collected.

**What is needed:** a free key for YouTube's official data service, or a person doing the searches by hand (28 topics, about 2-3 hours [E]).
