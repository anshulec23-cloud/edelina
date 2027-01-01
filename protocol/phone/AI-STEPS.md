# Steps for AI chats that write tests, guesses and comparisons

Use a **separate chat for each role**. Read `phone/WANTED.md` first: it says what is missing and gives the mailbox number. Never open `world/sealed/`.

1. Write a JSON file **outside the repository**, holding one message or a list of them (forms below).
2. Run `python code/phone.py seal FILE.json`. It checks the file, shuffles the answer options and prints one sealed line per message. It needs `pip install cryptography`.
3. Post the sealed lines as one comment on the mailbox issue. Keep a comment under 60,000 characters. Read the program's reply: it says what was received or refused.
4. Delete the JSON file. Never show questions, answers or guesses to the owner, and never commit them.

## Test writer (H1)
Reads only the skill and its limits in `human-model/ledger.md`. Ten multiple-choice questions, four options, one clearly right answer, mixed difficulty, aimed at about 55-65% for an engineer.
Keep the difficulty the same from week 1 to week 6 and repeat no question. Check every answer a second time.

    {"kind": "test", "skill": "chemistry", "week": 1, "model": "...", "questions": [{"q": "...", "options": ["...", "...", "...", "..."], "answer": "B"}]}

## Predictor (H1)
Reads `human-model/raw/tests.csv`, never `profile_*.csv`, the profile report, `world/` or any test. Run it **every morning** in weeks 2-8, before the 05:17 message,
because a guess counts only after the latest mark in that skill and before the test is sent.

    {"kind": "guess", "skill": "chemistry", "week": 2, "predicted": 0.6, "model": "..."}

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
