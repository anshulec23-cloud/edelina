# The project in plain words

This explains `PLAN.md` for a beginner. If the two disagree, `PLAN.md` wins.

**Status: nothing has started.** The plan is a draft. No one has been measured and no real job data has been
used. Every number below from a simulation is made up to test the rules, and is labelled.

## The idea

You are treated as "an engineer" and nothing more: no assumed field, no assumed country, no credit for past
achievements. The project asks three separate yes-or-no questions:

1. **Can AI predict your test scores?** (called H1)
2. **Does AI coaching teach you more than a good ordinary study method?** (H2)
3. **Does a simple job-market signal pick growing jobs, when checked on past data?** (H3)

"H" means hypothesis: a claim that a test could show to be wrong. The pass rules are fixed before any data
exists. That fixing is called the **freeze**. Without it, it is easy to move the goalposts after seeing results.

## Question 1: can AI predict your scores?

Before each test, the AI writes down the score it expects, such as 0.65 for 65%. Afterwards the guess is compared
with the real mark. The gap is the **error**. This is done 40 times.

A low error alone proves little, because most people score close to what they scored before. So the AI must beat
a simple formula that averages your earlier results and gives old ones less weight (the **Beta estimate**).

**To pass:** the AI's average error is at least 10% smaller than the formula's, and also at least 10% smaller than simply
repeating your last score. Luck must be an unlikely explanation for beating the formula.

- Example: the formula is wrong by 10 points on average. If repeating your last score is
  wrong by 12, the AI must be wrong by 9 or less: it has to beat the better of the two.
- **A fail does not mean the AI knows nothing.** In simulation, even an AI that knew your exact level failed
  about 4 times in 10 when your level was steady.
- If it fails, the AI's picture of you is not used for decisions.

## Question 2: does AI coaching help?

You learn 60 topics, in 30 pairs of similar difficulty. In each pair:

1. A coin decides which topic gets the AI-chosen method. The other gets the fixed method: testing yourself, with
   reviews spread over time.
2. A separate AI chat writes both tests, 30 questions each. You and the coach never see them early.
3. You spend equal time on both topics.
4. Seven days later you take both tests without AI.
5. A fresh chat marks both together, without knowing which method was used. You see no mark until both are done.

**To pass:** the AI side wins by at least 5 percentage points on average, and luck is an unlikely explanation.

- The coin matters. If you chose, you might give AI the easier topics.
- If AI coaching truly adds 10 points, the rule spots it about 8 to 10 times in 10, depending on how well the
  topics are matched (simulation). A true gain of only 5 points would
  be missed at least half the time.
- **Finish every pair you start.** A pair not finished by the end of week 24 counts as a 10-point loss for the AI side. This
  stops bad-looking pairs from being quietly dropped.
- If it fails, you use the fixed method. That is a good outcome too: it is free and
  [well supported by research](https://www.nature.com/articles/s44159-022-00089-1).

**What does past research suggest?** Mixed results, so do not assume a pass:

- *For AI:* in a Harvard physics course, students learned more with a purpose-built AI tutor than in an active
  class ([Kestin et al., 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/)). The comparison was a class, not
  self-testing with spaced review.
- *Against:* in a trial with nearly 1,000 high-school maths students, those given plain chatbot access scored 17%
  worse once it was removed. A version with safeguards did about the same as no AI
  ([Bastani et al., 2025](https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html)).

The linked papers were read only as search summaries, because the sites are blocked in the work environment. The
search was short and found no study making your exact comparison, so there is no honest percentage for your chance of passing.

## Question 3: does the job signal work?

**This test uses United States data only.** It says nothing directly about Kuwait or any other country.

The signal is called **shortage**. It scores each job by how fast its employment **and** its pay grew over the last
three years. The idea is that when both rise, employers may be short of people.

A **backtest** checks this on history: stand in an old year, pick the 20 top-scoring jobs, then see what happened
over the next three years. It needs the US files for every year from 2010 to 2025. That allows 10 starting years, 2013 to 2022.
With fewer, there is no verdict.

**To pass:** those 20 jobs must grow more than

- the 20 picked by employment growth alone (**momentum**), and
- 95% of 10,000 random picks.

**What a pass would not mean:**

- It cannot tell you which countries need engineers, because it is US-only.
- It covers all jobs, not only those an engineer can enter.
- It is about growth in jobs and pay, not whether you would be hired, enjoy the work or get a visa.
- The US statistics office cautions against comparing years in this data, because job codes and methods change.

So a pass lets the signal help make a shortlist. It never makes the choice.

## Choosing a direction

A direction is a possible path, such as a kind of job or product. Each gets a rough value:

> value = chance of success x benefit - cost

These are guesses given as ranges. The computer draws 10,000 combinations and counts how often each direction comes
first. **This formula is not tested by anything in the project.** Treat it as a thinking aid.

"No country limits" means every country is considered. It does not remove real barriers: visas, licences,
citizenship, money and time can still rule out an option.

## What it asks of you

| Weeks | What happens |
|---|---|
| 0 | You review and approve the plan (freeze) |
| 1-4 | Your starting skills, study hours and sleep are measured |
| 5-8 | Job market mapped, backtest run, three different directions chosen |
| 9-20 | Try all three directions; study 2 topic pairs a week |
| 21-52 | Build the chosen direction; finish the last pairs by week 24 |

**The study test is the big cost.** Two pairs a week is 4 topics and 4 tests. If each topic takes 1 hour and each
test 30 minutes, that is about 6 hours a week for 15 weeks, or 90 hours. This is an estimate; the plan does not set
study time. Decide whether you can afford it alongside your final year **before** the freeze.

Built-in brakes: university and work come first, and sleep averaging under 7 hours in a week means doing less.

## Known weak points

- **You are one person.** Results are about you, not about people in general.
- **You know which method you are using.** Your expectations can affect the result.
- **The 10 starting years overlap.** They hold only about 4 separate three-year periods, so the job test is weaker than
  "10 years" sounds.
- **Three pass rules had flaws, now fixed.** `protocol/RULE_FLAWS.md` explains what was wrong and what you chose.
- **Some details are undecided**, such as the exact review schedule. See `protocol/AMBIGUITIES.md`.

## What is in the folders

| Place | What it holds |
|---|---|
| `PLAN.md` | The full plan |
| `protocol/` | Open questions, fixed rule flaws, change log and blank log sheets |
| `human-model/raw/` | Your test results and daily logs. Only you write here. Empty now |
| `human-model/ledger.md` | AI predictions, results and failures. Empty now |
| `world/` | Job-market sources and directions. Empty now |
| `code/` | Programs that apply the pass rules, with tests |

To check the programs on made-up data: `python -m unittest discover -s code/tests`

## Small dictionary

- **Percentage points:** going from 60% to 65% is 5 points.
- **p-value:** roughly, how often a result at least this good would appear if there were no real effect. Small means luck alone
  is an unlikely explanation. It is not the chance that the claim is true.
- **Sign-flip test:** the way luck is checked here. It randomly swaps the sign of each difference many times and asks how
  often the total is as good as the real one.
- **Power:** the chance that a test spots an effect that is really there.
- **Simulation:** running the rules on invented data to see how often they give the right answer.
