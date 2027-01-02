# Attention test: rules, written before any result

2 January 2027. The YouTube test in `research2/skills/tests/` still has not been run, because YouTube's rules forbid automated visits. This is a cheap side check on a site with an open interface. It measures **attention among Hacker News readers**, not demand on YouTube.

**Question.** When someone posts about a bet's topic, how often does it get noticed, compared with all posts?

**Data.** Hacker News stories, 1 January 2025 to 31 December 2026, from `hn.algolia.com/api/v1/search_by_date`. Titles only, whole phrases in quote marks, typo matching off.

**Phrases, fixed now**

| Group | Phrases in the title |
|---|---|
| Bet 1, open chips | "tiny tapeout", "verilog", "fpga", "asic", "chip design" |
| Bet 2, power electronics | "power electronics", "power supply", "buck converter", "inverter", "gallium nitride" |
| Bet 3, faster AI | "vllm", "gpu kernel", "cuda", "nanogpt", "inference engine" |
| Bet 4, robot motors | "brushless motor", "motor controller", "robot arm", "actuator", "servo" |
| Bet 5, specifications | "formal verification", "lean 4", "theorem prover", "tla+", "formally verified" |
| Comparison | every story; and stories with "from scratch" in the title |

**Measures.** Stories found, and the share with 100 or more points. A second count keeps only links to youtube.com or youtu.be.

**How it will be read, fixed now**
- A group is "noticed more than usual" if its share is at least 1.5 times the share for all stories and the 95% ranges do not overlap. "Less than usual" is the reverse. Otherwise "no clear difference".
- Fewer than 100 stories in a group: "too few".
- Video counts are shown whatever they say. Fewer than 30 videos: "too few".

**Known limits, before looking.** One website, English, mostly programmers. Phrases are my choice. A story that fits two phrases in a group counts once. Points are not learning, pay or subscribers.
