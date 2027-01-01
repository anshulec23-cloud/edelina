# world/

Sources and direction estimates. `sealed/` holds the world map (PLAN.md section 12).

**Do not open `sealed/` before the owner has checked the profile report.** This applies to the owner, the coach, the AI that makes H1
predictions, the chats that write or grade tests, and the profile chat. The files are numbered so that their names say nothing.

## To open it, after the report is checked

1. Write both dates in `human-model/ledger.md` under "World map opened".
2. Delete the `world/sealed` lines from `.claude/settings.json` and `.gitattributes`.
3. Start with `sealed/INDEX.md`.

If someone sees part of it early, record that in the ledger under Failures.
