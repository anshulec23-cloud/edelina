# Ambiguities and assumptions

For PLAN.md version 1.6, written 2026-12-31 and updated 2027-01-01 by Claude Opus 5.6. Nothing here changes
the plan. "Current choice" is what the scaffold or `code/scoring.py` does until the owner decides.
Simulated figures come from made-up data under stated assumptions; they are estimates.

Flaws found in the pass rules on 2026-12-31 are in `RULE_FLAWS.md`. The owner approved fixes for all three.

## Update for version 1.5: new test rules and phone logging

- **Where this section and an older one disagree, this one wins.** It settles who writes H1 tests, the number of skills, the H1 schedule check and who flips the coin.
- **The questions are not written yet.** `python code/phone.py tests` writes them. Two models must agree on each answer, but no person checks the questions or their difficulty.
- **The predictor must run every morning** in weeks 2-8. Without its guess a test is not sent. A daily scheduled task in the guess chat runs `python code/phone.py guess`.
- AI chats post with the owner's GitHub account, so the program can't tell a chat's message from the owner's. *Current choice:* sealed lines count only in the
  mailbox, and plain replies only in the daily messages.
- The owner could open the seal with the password, and can see AI chats that wrote a test or guess. *Current choice:* do not look.
- Study minutes in H2 are reported by the owner. The program only checks that enough time has passed.
- The simulations assume free answers, not the 25% from guessing in multiple choice. This was not simulated.
- "Seeing a guess early" can't be detected. If it happens, the owner removes that prediction by hand, and H1 is then incomplete.

## Update for version 1.4: how the probes are run

- The owner said the text is written without seeing the questions, but not where the questions come from. They are written from the finished text. Otherwise a test could ask about things the text
  leaves out, and a low gain would say nothing about learning.
- So "learning speed" means points gained from reading and recalling one short text. It may not hold for lessons, videos or practice.
- Settled in version 1.6: 8 minutes reading, then 12 minutes recalling and checking. The plan still does not set the length of a text. *Suggested:* choose it before the first probe, short enough to read in 8 minutes.

## Update for version 1.3: niches and rankings

- "Best 30" is read as the 30 highest scores under the committed rules with equal weights. It is not a judgement that they are good.
- The owner chose the measures; the bands, the meaning of "little discussed" and the treatment of gaps are Claude's (`world-research/RULES.md`). The bands are
  round numbers, not taken from research.
- **Seeing the ranking can steer the choice of direction** in weeks 7-8. The plan says it neither chooses nor rules one out. Nothing enforces that.
- The 12-month and 24-month predictions fall due at the end of 2027 and 2028. The plan has no step for checking them. *Suggested:* the owner sets reminders.

## Update for version 1.2: the sealed world map

- "Until the profile report is done" is read as: until the owner has checked it, the same gate as for market research.
- The seal is wider than the owner asked. It also covers the H1 predictor and the chats that write or grade tests, because
  economics/finance is a tested skill and textiles is a probe topic.
- **The seal is not a lock.** The files are plain text in the owner's repository. The text could also appear in the working steps of the
  session that made the map, so do not open those, and do not let a coach or profile chat search past sessions.
- H1 make-up tests run until the end of week 8, so the owner may read the map before a late economics/finance test. *Suggested:* take that
  skill's make-up tests before opening the map.
- "Neutral" is judged by a separate agent. Agents built on the same kind of model can share blind spots, so their agreement is not evidence.

## Update for version 1.1: the user profile

- **Market research shrinks from 4 weeks to 2** (weeks 7-8), because it now waits for the report and week 9 does not move.
- **The profile is noisy.** Assuming scores near 65% and independent questions, question luck alone puts the average gain or
  retention over 5 probes about 20 points off either way (95% range). It also mixes up topics, times of day and weeks.
- Focus, enjoyment and persistence are self-reported, by someone who knows they are being measured. Focus on skill tests also depends on the skill.
- H1 is protected as far as possible: its tests do not move, and its AI does not see the profile. But rating focus after a test, and
  extra testing, could still change how the subject behaves. Nothing measures that.
- "Overlap the 8 tested skills" is the owner's judgement. `user_profile.py` catches only repeated names. It does not change any H2 score.
- A free-choice hour could touch a later H2 topic. *Current choice:* choose H2 topics that are new to the subject.
- The plan does not say who may comment on the report before the owner checks it. *Current choice:* nobody else.

- The 5 probe topics are named in the ledger. The owner gave the topics; Claude filled in their order (as listed) and the
  morning, afternoon, evening rotation. Contract law may lean on argument analysis, a tested skill, and linguistics on logic.
  Both were kept: overlap is the owner's judgement, and it can be avoided by what the separate chat puts in the tests.

## Update for version 1.0

Where this section and an older item below disagree, this section wins.

**Settled:** items 4 to 7, 9, 18 and 38, the "none" option in 14, the format in 16, the code changes in 34 (H3's second check), and
repeated topics in 39.

**Still open:**

- The maximum loss is 4,000 rupees. It is read as Indian rupees and one total shared by all directions;
  the owner was told this before approving the freeze.
  The scorer does not apply it; the owner tracks what is left.
- *Settled:* the 8 skills are named in the ledger. Do not swap them later. `h1` does not check the names, the number
  of skills or the weekly rhythm.
- Nobody is named to write the H1 tests. The coach may not see them, so a separate chat is needed, as in H2.
- "Similar difficulty" and "share no content" (item 8) are the owner's judgement. The scorer catches only repeated topic names.
- The scorer cannot check the days of the three fixed-method sessions, or that the AI's plan came first or stayed within its limits.
- Study time must be exactly 45 minutes and the test exactly 7 calendar days after the last session, or the pair is broken.
- The week 50 check has only 8 tests, so it is noisy. It is not scored by the code.
- Nothing totals the hours. The owner tracks the 10-hour limit.
- The layout of the BLS crosswalk file was not seen, because the site is blocked here. The reader looks for its column names and stops
  with a message if it cannot read them. Codes that are not on the list are left out of H3's second check.

## A. Settle before freezing

These can change a verdict or make it meaningless.

1. **H1's baseline: decided on 2026-12-31.** The AI must now beat the section 4 Beta estimate and the last score, and pass a
   sign-flip test. Still open:
   - Settled: the owner confirmed a one-sided test.
   - **H1 is now hard to pass.** In simulation (8 skills, 5 weekly predictions each, 20 items), an AI
     that knew the subject's true skill exactly passed 53% of runs if skill was stable (39% two-sided),
     and 82% if skill drifted by about 5 points a week (71% two-sided). So a fail does not show the AI
     knows nothing. Copies of the formula with small random changes passed under 1%.
   - "The same earlier data" fixes what the formula sees: results recorded up to the prediction. It is
     unclear whether the AI may also use daily logs. *Current choice:* not checked.
2. **H3 and section 4: decided on 2026-12-31.** H3 now says it tests only the shortage signal, not V_j.
   Nothing in the plan tests V_j. *Current choice:* V_j is an untested aid.
3. **H3's margin: decided on 2026-12-31.** It must beat momentum and the 95th percentile of random
   rankings. Still open:
   - Settled: at least 10 test years, from the files for 2010 to 2025.
   - Related occupations rising and falling together are not fully handled. In simulation a useless
     signal then passed about 8% of runs, against 5% when occupations moved independently.
   - Occupations with a unique set of test years keep their own score in every shuffle.
4. **H1 has no schedule, skill list, test length or deadline.** Can H2 tests count? *Current
   choice:* the first 40 eligible tests in test order, from `tests.csv` only.
5. **Broken or unfinished H2 pairs: decided on 2026-12-31** (section 6, step 6). Still open: the plan
   gives no start date, so "the end of week 24" has no calendar date. *Current choice:* the scorer needs
   the date typed in, ignores results after it, and counts pairs never assigned as -10 points too.
   **The stages now overlap.** H2 runs to week 24, but a direction is picked by week 20 and building
   starts in week 21. *Current choice:* those dates are unchanged and the table shows the overlap.
6. **How equal is "equal study time", and how exact is "7 days later"?** *Current choice:*
   identical minutes and exactly 7 calendar days. This is strict; a tolerance must be set in advance.
7. **What is the "fixed method", exactly?** Self-testing with spaced review needs a set schedule.
   The AI may also choose that same method, which would make the pair a comparison of nothing.
   *Current choice:* none; the scorer cannot detect it.
8. **Who judges "similar difficulty", and how?** *Current choice:* none.

## B. Other ambiguities in the plan

9. "At least 10% lower" could mean 10% or 10 percentage points. *Current choice:* AI error is at
   most 0.9 times the Beta estimate's error.
10. A first test in a skill has no earlier data. *Current choice:* it is excluded and counted.
11. "Age in weeks" could be whole or fractional. *Current choice:* fractional.
12. "Each result" could be a test or a question. *Current choice:* every question counts, so longer
    tests carry more weight.
13. The shape of the p, B and C ranges, and whether they move together, is not stated. *Current
    choice:* uniform and independent; a tie shares the draw; the random seed is fixed at 0.
14. "How often each option ranks first" favours wide, risky ranges, and "none" is not an option in
    the draws although stage 9-20 allows it. *Current choice:* scored literally, with mean V printed too.
15. "Average sleep in a week" does not define the week or missing days. *Current choice:* Monday to
    Sunday, averaged over logged days, with the number of days printed. "Reduce workload" has no amount.
16. "Pass mark" for a direction has no format or deadline. *Current choice:* a free-text column, not scored.
17. "Confidence level" has no scale. *Current choice:* low, medium or high with a reason.
18. Section 8 success has no number or minimum, and "prediction error has fallen" has no comparison
    period. *Current choice:* not scored.
19. Section 6 asks for a coin flip but not who flips it or how it is evidenced. *Current choice:* the
    owner records it before study; heads gives topic 1 the AI-chosen method.
20. "Test without AI" and "the subject does not see the tests" depend on the owner. The subject also
    knows which method is in use, so only the grader is blind.
21. "Fresh Opus session" (Judge) has no version. *Current choice:* left as written.
22. PLAN.md is still labelled 0.1 after the model-name edit. *Current choice:* the change log
    records the edit; the owner decides on a new number.

## C. Assumptions made for the scaffold

23. The owner writes everything in `raw/`. AI may read it but not append to it. A correction is a
    full new row naming the row it replaces. The scripts do not prevent edits; Git history shows them.
24. Section 9 has no place for templates, so they are in `protocol/templates/`. `raw/`, `wiki/` and
    `world/` are empty apart from placeholder files.
25. The first prediction for a test stands. Later ones are ignored and counted, and so are tests
    with no prediction or a late one. Times are typed by hand, so they are only as reliable as the log.
26. H1 predictions are proportions from 0 to 1, and all skills count equally per prediction.
27. H1 gives no verdict until 40 predictions are complete, and H2 none until 30 pairs are complete or
    its deadline has passed. Extras are ignored.
28. The H2 scorer checks the assignment and test-writing times only roughly, because it knows total
    study minutes and the end time, not each session.
29. The Python standard library is enough. `code/` must not become a package (no `__init__.py`),
    because Python already has a module named `code`.
30. `backtest.py` was not run on real data. It was split into two functions so that `scoring.py` can
    reuse its rankings; its output is the same. It now stops on files it would have misread. Its default folder, `data`, is not in section 9, so
    `scoring.py h3` asks for the folder.
31. "5 points" in H2 means percentage points, so 1.5 marks on a 30-item test. A test without exactly 30
    items breaks the procedure.
32. H2's power figures assume average scores near 65%, topics varying by 10 points and independent
    items. If paired topics differ by about 10 points, a real 5-point gain passes only 38% of the time.

## D. Added by the audit of 2026-12-31

33. **H3 uses United States data only** (BLS OEWS). The plan sets no country limit, but a pass would say
    nothing about Kuwait or anywhere else. It also ranks every occupation, not only those open to an
    engineer. *Settled:* the plan and `PLAIN.md` now say so.
34. **BLS does not design OEWS for comparing years.** A BLS presentation says it cautions against
    time-series use, because job codes, methods and scope change and each release pools three years of
    survey panels ([slides](https://apps.bea.gov/fesac/meetings/2024-12-13/Wolfe.pdf); read only as a
    search summary, because the site is blocked here). Occupations whose code changed drop out, and these
    may be the fastest-changing ones. *Current choice:* `h3` prints how many were dropped per year.
    A code that kept its number but changed its meaning is not detected.
35. Occupations whose wage is too high to publish (`#`) are dropped too, even if this happens only in the
    outcome year. That removes some winners. *Current choice:* dropped and counted if in the outcome year.
36. The backtest ranks on year t data as if known in year t. BLS publishes it later, so a real user
    would act later than the backtest assumes. *Current choice:* unchanged.
37. The backtest also prints a "high pay" ranking. H3 does not require beating it.
38. Before H1 has a verdict, the plan does not say whether the subject model may be used for decisions.
    *Suggested:* treat "incomplete" as "not passed".
39. A topic could appear in two H2 pairs, so it would already be partly learned. The scorer does not check.
40. If a result is corrected after a prediction was made, H1's formula uses the corrected mark, which
    did not exist at the time of the prediction. This should be rare and small.
