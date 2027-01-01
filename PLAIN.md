# The project in plain words

This explains `PLAN.md` for a beginner. If the two disagree, `PLAN.md` wins.

**Status: nothing has started.** The plan was frozen as version 1.0 on 31 December 2026. Later versions:
1.1 adds a profile of how you work, 1.2 allows a sealed map of the world's industries, 1.3 widens that map to
100 or more niches and lets it rank them, 1.4 (1 January 2027) fixes how the small learning trials are run, and 1.5 (same day) makes the
three tests harder to fool and adds phone logging, and 1.6 (same day) splits the study time in the small learning trials. Week 1 starts on Monday 4 January 2027 if phone logging works by 21:00 on 3 January, otherwise on 11 January
with every later date a week later. No one has been measured and no real job data has been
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

Before each test, the AI writes down the score it expects, such as 0.65 for 65%, and seals it so you can't see it. Afterwards the guess is
compared with the real mark. The gap is the **error**. This is done 80 times.

You take one 10-question test a week in each of 16 skills, for 6 weeks. The list is in `human-model/ledger.md`. The first test in each skill only
sets a starting point, so the other 5 weeks give 16 x 5 = 80 predictions. A missed test can be made up until the end of week 8. Fewer than 80 by
then means no result, which is not a pass.

A low error alone proves little, because most people score close to what they scored before. So the AI must beat **ten simple formulas**. Examples:
repeat the last score; average your old marks; or average them and add a few points a week because people improve.

**To pass:** the AI's average error is at least 5% smaller than that of every one of the ten formulas, and luck is an unlikely explanation each time.

- In simulation, an AI that knew your exact level passed 84 to 98 times in 100, but only 46 if all your skills are nearly alike.
- Ordinary formulas passed 0 to 6 times in 100. A formula tuned with hindsight passed up to 31 times.
- If it fails, the AI's picture of you is not used for decisions.

## Question 2: does AI coaching help?

You learn 60 topics, in 30 pairs of similar difficulty. The two topics share no content, and no topic is used twice. In each pair:

1. A separate AI chat writes both tests, 30 questions each. You and the coach never see them early.
2. Then a program flips a coin that decides which topic gets the AI-chosen method. The other gets the fixed method: three 15-minute
   sessions on days 1, 3 and 5, mostly testing yourself.
3. You study each topic for 45 minutes in total, with the same materials and tools. The AI may change only the order,
   explanations, practice questions and timing. It writes its plan down first.
4. Seven days after your last session on a topic, you take its test without AI. For the fixed method that is day 12.
5. A fresh chat finds test questions you had already practised, and these are left out. A program then marks both tests. You see no mark until both are done.

**To pass:** the AI side wins by at least 5 percentage points on average, luck is an unlikely explanation, and no more than 3 pairs are unfinished.

- **A pass is not proof.** Useless coaching passes about 2% of the time if all goes well, but up to about 10% if several things go wrong at once.

- The coin matters. If you chose, you might give AI the easier topics.
- If AI coaching truly adds 10 points, the rule spots it about 8 to 10 times in 10, depending on how well the
  topics are matched (simulation). A true gain of only 5 points would
  be missed at least half the time.
- **Finish every pair you start.** A pair not finished by 20 June 2027 (the end of week 24) counts as a 10-point loss
  for the AI side. This stops bad-looking pairs from being quietly dropped. The average of finished pairs is also shown, but it
  cannot change the result.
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
three years. The idea is that when both rise, employers may be short of people. But it measures growth, so a pass does not prove a shortage.

A **backtest** checks this on history: stand in an old year, pick the 20 top-scoring jobs, then see what happened
later. The three years that count start two years after the pick, because each file mixes three years of surveys and would otherwise show a
false trend. It needs the US files for every year from 2010 to 2025. That allows 8 starting years, 2013 to 2020.
With fewer, there is no verdict.

**To pass:** those 20 jobs must grow more than

- the 20 picked by employment growth alone (**momentum**), and
- 99% of 10,000 random picks.

**They must do this twice:** once with all jobs, and once without the jobs whose codes were split, merged or changed. The US
statistics office brought in new job definitions between 2019 and 2021. That can look like steady growth. In an earlier simulation of the old rule,
with 5% of jobs redefined, a useless signal passed 7% to 50% of the time without this second check and about 5% with it. How big
the real effect is, nobody has measured here. The check will not catch every changed definition.

Growth here means employment times typical pay, compared with the average job. Jobs without the same code in all four years needed are
left out and counted.

**What a pass would not mean:**

- It cannot tell you which countries need engineers, because it is US-only.
- It covers all jobs, not only those an engineer can enter.
- It is about growth in jobs and pay, not whether you would be hired, enjoy the work or get a visa.
- The US statistics office cautions against comparing years in this data, because job codes and methods change.

So a pass lets the signal help make a shortlist. It never makes the choice.

## Your profile (weeks 1-6)

Before any job-market research, the project looks at how you work. This part is **exploratory**: it cannot pass or fail, and it
changes nothing in the three questions above.

| What | How |
|---|---|
| Interest | One hour a week on anything you like. Note what you chose, how much you enjoyed it and whether you wanted to go on |
| Focus and best hours | Rate your focus from 1 to 5 after each test and free hour. In a probe, rate it before the hard problem |
| Learning speed | A short test, 20 minutes of study on a new topic, then another short test |
| Memory after 7 days | A third short test one week later |
| Persistence | How long you stay with a hard problem (10 minutes at most), and how many sessions you skip |

A **probe** is one of these small learning trials. There are five, on five unfamiliar topics: music theory,
contract law, art history, linguistics and textiles. They cannot be any of your 16 tested skills, and
you cannot use them again in question 2.

You study all five the same way: 8 minutes reading one short text, then 12 minutes recalling it from memory and checking, with no AI help. One chat writes
the text without seeing any questions. Another then writes 30 questions of one type from it and splits them at random into the three tests.

At the end of week 6 (14 February 2027) an AI chat writes a report. Every claim shows its evidence, how sure it is and what would prove
it wrong. "High" confidence is not allowed, because six weeks is short.

**How rough is it?** Five probes with 10-question tests can put your average learning speed about 20 points off either way, from
question luck alone (an estimate, assuming scores near 65% and independent questions). Treat it as a hint, not a measurement.

Market research starts only after you have checked the report, with one exception. AI agents may already make a **sealed map** of the
world's industries and of at least 100 niches (narrow markets). The niches are scored 0-5 on seven measures, by rules fixed before the search
(`protocol/world-research/RULES.md`). The top 30 are studied and the top 10 attacked by a separate agent. A high score means fast change and tight
supply. It does not mean "good for you", and the map gives no advice.
You, the coach and the profile chat do not open it until you have checked the report, because knowing what is in it could change what you
choose, enjoy or score. The seal is a promise, not a lock.

The report can suggest directions to look at, but it cannot choose one.

## Choosing a direction

A direction is a possible path, such as a kind of job or product. Each gets a rough value:

> value = chance of success x benefit - cost

These are guesses given as ranges. The computer draws 10,000 combinations and counts how often each direction comes
first. **This formula is not tested by anything in the project.** Treat it as a thinking aid.

"Carry on as now" is always one of the options and scores zero. Your loss limit is 4,000 Indian rupees in total, on top of
your Claude subscription. All three directions share it. Any direction that could lose more than what is left is out, however good its
value looks.

Each direction also needs a pass mark that names an outside event, a number and a date. For example: "two paying customers by
1 May 2027".

"No country limits" means every country is considered. It does not remove real barriers: visas, licences,
citizenship, money and time can still rule out an option.

## What it asks of you

| Weeks | What happens |
|---|---|
| 0 | You review and approve the plan (freeze) |
| 1-6 (from 4 January 2027) | Skill tests, study hours, sleep and your profile; profile report at the end |
| 7-8 | Job market mapped, backtest run, three different directions chosen; missed skill tests made up |
| 9-20 | Try all three directions; study 2 topic pairs a week |
| 21-52 | Build the chosen direction; finish the last pairs by week 24; one last test per skill in week 50 |

**Your limit is 10 hours a week for everything.** Estimated use, not counting time to set up tests:

- Weeks 1-6: 8 skill tests a week. At 20 minutes each, about 2.7 hours. The profile adds at most 1 hour 50 minutes, so about 4.5 hours in all.
- Weeks 7-8: market research has 2 weeks instead of 4. The sealed map gives it a head start, but it must be checked again.
- Weeks 9-23: 4 topics at 45 minutes and 4 tests at about 30 minutes, so about 5 hours a week, or 75 hours in all.
  That leaves about 5 hours a week for all three directions.

Built-in brakes: university and work come first, and sleep averaging under 7 hours in a week means doing less. When time is
short, cut direction work first, then study pairs. You can stop at any time, for any reason. Dropped pairs may make question 2 fail,
and that is acceptable: you then use the fixed method.

## Known weak points

- **You are one person.** Results are about you, not about people in general.
- **You know which method you are using.** Your expectations can affect the result.
- **The 10 starting years overlap.** They hold only about 4 separate three-year periods, so the job test is weaker than
  "10 years" sounds.
- **Passing all three questions would not prove the whole idea.** It would not show that AI can pick and deliver a good career.
- **Four pass-rule flaws were found and fixed.** `protocol/RULE_FLAWS.md` explains what was wrong and what you chose.
- **Some details are undecided.** See `protocol/AMBIGUITIES.md`.

## Logging on your phone

You reply to messages in the GitHub app: `start`, then your letters, and three numbers in the evening. A program does the rest. The steps are in
`protocol/phone/PHONE-STEPS.md`. Free hours and probes are still logged by hand.

## What is in the folders

| Place | What it holds |
|---|---|
| `PLAN.md` | The full plan |
| `protocol/` | Open questions, fixed rule flaws, change log and blank log sheets |
| `human-model/raw/` | Your test results and daily logs. Only you and the phone program write here. Empty now |
| `human-model/ledger.md` | AI predictions, probe topics, study plans, results and failures. Empty now |
| `world/` | Job-market sources and directions. `world/sealed/` holds the map: do not open it yet |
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
