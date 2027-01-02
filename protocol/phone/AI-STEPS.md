# Steps for AI chats that write tests, guesses and comparisons

Use a **separate chat for each role**. Read `phone/WANTED.md` first: it says what is missing and gives the mailbox number. Never open `world/sealed/`.

The question chat and the guess chat each run one command (below). The others work by hand:

1. Write a JSON file **outside the repository**, holding one message or a list of them (forms below).
2. Run `python code/phone.py seal FILE.json`. It checks the file, shuffles the answer options and prints one sealed line per message. It needs `pip install cryptography`.
3. Post the sealed lines as one comment on the mailbox issue. Keep a comment under 60,000 characters. Read the program's reply: it says what was received or refused.
4. Delete the JSON file. Never show questions, answers or guesses to the owner, and never commit them.

## Question chat (H1)
Runs one command, which writes the tests for every skill and week still missing:

    python code/phone.py tests

A separate model call without tools or files writes the questions. A second model answers them without the key, and a question is used only if both agree. All six weeks of a
skill are written together and dealt out at random, so no week is harder by design. Only counts are printed. Run it again if a skill fails.

## Guess chat (H1)
Runs one command **every morning** in weeks 2-8 (week 1 needs no guess), before the 05:17 message, because a guess counts only after the latest mark in that skill and before the test is sent:

    python code/phone.py guess

The model that guesses gets only skill names, dates and marks. It can't open files, so it can't see tests, answer keys, `profile_*.csv` or `world/`. Only a count is printed.

## Test writer (H2), from a different lab than the coach's model
Thirty questions for each topic, in the same form as above. A chat that is not the coach has first judged the two topics to be of similar difficulty. At most four weeks ahead, in order.

    {"kind": "pair", "pair": 1, "topics": ["...", "..."], "similar_difficulty": true, "tests": [[30 questions], [30 questions]], "model": "..."}

## Coach (H2)
After the last study session on a topic and before its test, save every practice question and worked example, once for side A and once for side B.

    {"kind": "practice", "pair": 1, "side": "A", "questions": ["..."], "model": "..."}

## Matching checker (H2)
When `WANTED.md` lists a pair: compare the saved practice questions in `phone/state.json` with the questions sent in the daily messages. Do not look up which side was the AI method.
List the question numbers that ask for the same fact or solution. The program then marks both topics.

    {"kind": "matches", "pair": 1, "left_out": {"A": [3, 17], "B": []}, "model": "..."}
