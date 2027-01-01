# How the trend search is done

Started 2027-01-01. Only `research2/trends/` is written. `world/sealed/` is not opened. This builds on `research/` and does not change it.

## What counts as an early signal
A change that (a) is measurable now, (b) started recently or sped up recently, and (c) is not yet common knowledge.
Things already covered as big stories in `research/REPORT.md` (AI data-centre spending, memory chips, turbines and transformers, GLP-1 drugs as a class, stablecoins) do not count. A less noticed consequence of one of them can.

## Labels, kept from `research/METHOD.md`
- **[F]** fact from a dated source. **[E]** estimate or forecast. **[G]** guess, with what would change it.
- Reading marks: `data` = I pulled the number from a database; `full` = page opened; `abstract`; `search` = only a search summary seen, so weaker.

## Seven kinds of evidence
Papers, patents, code, funding, hiring, policy, and expert disagreement. Also counted: sales, orders, prices and regulatory filings.
Evidence is either **talk** (papers, press, forecasts, announced plans) or **commitment** (money paid, orders, staff hired, laws in force, users, products shipped).

## Grade, fixed before the search
| Grade | Needs |
|---|---|
| **A** | At least three kinds of evidence from independent sources, at least one of them commitment, a comparison with a rival explanation, and it survives the attack |
| **B** | At least two kinds, at least one of them commitment, and it survives with corrections |
| **C** | Talk only, one source, or a serious unanswered objection. A watch item |
| **Dropped** | The attack showed it is wrong, old news, or not rising. Kept in the file with the reason |

Stage: **seed** (research or first users), **early** (first paying buyers or first rules), **climbing** (clear growth, still not widely noticed), **crowded** (too late to call early).

A grade says how good the evidence is. It does not say the trend is large, good, or worth joining.

## Each finding must have
1. One-sentence claim, and the stage.
2. Dated evidence, by kind, with links and reading marks.
3. The size compared with something (a share, not just a percentage rise from nothing).
4. Who disagrees, and why.
5. The best rival explanation.
6. A dated test that could prove it wrong, with a chance and the basis for the chance.
7. What to watch next.

## Attack
Every finding is attacked by an agent that did not write it. The attacker re-checks the key numbers, looks for earlier dates (is it old news?), looks for counter-evidence, and gives a verdict: **stands**, **stands with corrections**, **downgrade**, or **drop**. Attacks and answers are kept in `attack/`.
Scouts and attackers are the same kind of AI, so their agreement is not evidence.

## Base rates used
- Hot research subfields: 41-49% of the top fifth stay there four years later, against 20% by luck (`research/signal-tests`, T12). That is about papers only.
- Announced is not built: 13% of US power capacity that asked for a grid connection in 2000-2020 was running by 2025 (`research/batches`).
- More base rates come from the tests in `data/RULES.md`.

## Limits known at the start
- Many sites are blocked here, so much evidence is `search` only.
- www.sec.gov and data.sec.gov refuse visitors without a contact address; none was given.
- English-language sources dominate, which biases what looks "early".
- BLS OEWS wage and employment files are not used, because hypothesis H3 in `PLAN.md` needs them untouched.
- Nothing here is investment or career advice.
