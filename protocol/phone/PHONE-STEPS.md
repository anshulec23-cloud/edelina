# Phone steps

## Once, before 21:00 on 3 January (about 10 minutes)

1. Merge the version 1.5 pull request. *(Done on 1 January.)*
2. Install the **GitHub** app, sign in and allow notifications.
3. In your phone's **browser**, open the repository. Go to **Settings → Secrets and variables → Actions → New repository secret**.
   - Name: `PHONE_KEY`
   - Secret: a long password you make up, at least 16 characters. Save it in your password manager. **If it is lost or changed, sealed tests can't be opened.**
4. In the GitHub app, open the repository, tap **Issues**, and create a new one with the title `go`.
5. Wait about 2 minutes. A message called **Practice** arrives. Do what it says: reply `start`, then your letters and focus, then `7.5 3 0`.
6. It answers **Everything works**.

Then start the question chat, which sends the tests, and the guess chat (`AI-STEPS.md`). Only after both does week 1 start on 4 January. Otherwise it starts on 11 January.

## Every day

| You want to | Reply |
|---|---|
| Begin the next test | `start` |
| Send answers and your focus, 1 (low) to 5 (high) | `ABDCA BDCAA 4` |
| Skip a question | `-` in its place |
| Leave a test you have not started | `later`, or nothing |
| Give hours of sleep, study and work, in the evening | `7.5 3 0` |
| Correct those three numbers | Send them again |
| Log study in weeks 9-24 | `done 3A 15` |

- An answer takes 1 to 2 minutes to appear.
- **Never edit a reply.** Send a new one.
- Don't open the issue called **Mailbox**, or the chats that write tests or guesses.
- Use pen and paper, but no AI, notes or search, during a test.

## If nothing happens

Open the repository in the browser, tap **Actions**, then **Phone**. A red mark means a run failed: show it to Claude. Nothing is lost, because the next run reads your messages again.
