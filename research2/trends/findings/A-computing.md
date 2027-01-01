# A. Software, AI, security, chips, quantum, telecoms
Written 2027-01-01. Searches run: about 55 web searches and 150 database counts.

**Read this first.** News pages, company blogs and nist.gov were blocked here. Every web item is `search` (a summary was seen, not the page). `data` rows I pulled myself. GitHub counts are of public repositories. AI tools now create many of them: new repositories rose from 57.5m (2025) to 97.4m (2026). So I compare shares, and where possible count only those with 5 or more stars.

> **Corrected after the attack** (`../attack/A.md`). Chances marked "now" replace the scout's. Final grades are in `../attack/ANSWERS.md`.
> **Paper counts.** OpenAlex rebuilt its index in November 2025, so raw counts before and after are not alike. Counts in vetted journals only are in `../data/papers_core_recheck.csv`.

## A1. Hollow fibre: cable with air in the middle starts to be bought
**Claim.** Orders for cable that carries light through air instead of glass, which is faster, grew in 2026 from small lots to tens of millions of dollars, in both China and the US. **Stage:** early. **Proposed grade:** B.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Orders, China | YOFC won all of a China Telecom Guangdong purchase worth 159m yuan. It calls this China's largest single hollow-core purchase. The lot also included G.654.E, a premium glass cable. No split or kilometres were given. It is a framework deal with no promised volume, so the sum is a ceiling | [Sina Finance](https://finance.sina.com.cn/stock/bxjj/2026-08-13/doc-ininctav3580301.shtml), 2026-08-13, `search` |
| Orders and funding, US | Relativity Networks: $40m follow-on order from an unnamed large cloud firm, and $22m raised | [DCD](https://www.datacenterdynamics.com/en/news/relativity-networks-completes-22m-raise-as-hollow-core-fiber-provider-secures-40m-hyperscaler-contract/), Aug 2026, `search` |
| Users | Microsoft says it has met its goal of 15,000 km and that customer traffic runs on it, with ten times more planned by end-2028. Not audited. It bought the maker in 2022 | [Microsoft](https://techcommunity.microsoft.com/blog/azurenetworkingblog/hollow-core-fiber-in-azure%E2%80%99s-network-delivering-in-2026-and-scaling-what%E2%80%99s-next/4582365), 2026, `search` |
| Prices | Analyst estimate: $3,000-5,000 per fibre-km; about 10% of output is usable, against over 95% for normal fibre | [MapYourTech](https://mapyourtech.com/cost-per-kilometer-hollow-core-against-smf-builds/), mid-2026, `search` |
| Papers | "hollow-core fiber": 228 (2024), 266 (2025), 299 (2026, incomplete). Per 100,000 articles: 3.8 each year, flat. In vetted journals it rose modestly: 5.9 (2023) to 7.6 (2026) | OpenAlex, title and abstract, type:article, `data` |

**Compared with what.** Tiny. The 2026 shortfall of ordinary fibre alone is put at 180m fibre-km ([TrendForce](https://www.trendforce.com/presscenter/news/20261019-13275.html), 2026-10-19, `search`). Microsoft's 15,000 km is under 0.01% of that (the two kilometre counts may not match exactly).
**Who disagrees.** An analyst at CRU expects no price match with normal fibre for ten years and small volumes to 2030. MapYourTech's cost study: a joint costs about $150 against $15, so the premium pays only where delay or distance matters.
**Best rival explanation.** It is one more piece of AI data-centre spending by a few giants, not a new general cable. Papers rose only modestly, so this is mostly buying, not a research wave.
**Test.** By 31 Dec 2027, at least one more publicly reported hollow-core purchase of $20m or more; frameworks and mixed lots count. **Now 85%** (was 80%). Basis: two in August 2026 alone; judgement.
**Watch next.** Price per km, usable share of output, tenders by China Mobile and China Unicom.

## A2. Phone masts that also work as drone radar
**Claim.** Mobile networks are starting to be offered as sensors that spot drones carrying no SIM card. **Stage:** seed to early. **Proposed grade:** B, cut to C by the attack: no outside paying buyer was found.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Policy, China | Five ministries: phone coverage of at least 90% of public low-altitude air routes by 2027. On sensing, the text only asks for **small-area trials** | [Hunan government copy](http://www.hunan.gov.cn/zqt/zcsd/202602/t20260211_33914782.html), 2026-02-03, `search` |
| Built, China | China Mobile: 505 sensing masts (mid-2025), later "over 700" in 18 provinces, and over 1,000 in November 2026 ([C114](https://m.c114.com.cn/w6544-1321658.html), one outlet). China Telecom: 205 | [Sina](https://t.cj.sina.com.cn/articles/view/7734357053/1cd00ec3d00101vzoa), about 2025; [Sina](https://finance.sina.cn/2026-02-11/detail-inhmkcry1114535.d.html?vt=4), 2026-02-11, `search` |
| Product, Europe | Ericsson launched a sensing system on 2 Nov 2026. Small customer pilots in 2027, wider use from 2028. Tried in Texas, Helsinki and Poland | [Ericsson](https://www.ericsson.com/en/press-releases/2026/11/ericsson-brings-drone-detection-capabilities-to-mobile-networks), Nov 2026, `search` |
| Product, US | Lockheed Martin plans a paid drone-alert subscription on Verizon's 5G, general sale in 2027 | [Light Reading](https://www.lightreading.com/5g/lockheed-martin-preps-drone-detection-service-via-verizon-5g), Aug 2026, `search` |
| Contract | Nokia's US federal arm won a defence contract for a prototype only; value not disclosed | [ExecutiveBiz](https://www.executivebiz.com/articles/nokia-federal-solutions-dow-rapid-5g-6g), 2026, `search` |
| Papers | "integrated sensing and communication": 229 (2023), 544, 1,045, 1,817 (2026). Per 100,000: 4.2 to 22.9 | OpenAlex, as above, `data` |

**Compared with what.** About 1,200 known sensing masts against [5.306m Chinese 5G base stations](https://m.21jingji.com/article/20261228/herald/6f29fd8cc00bf250a26fa6a3833ec619.html) (end Nov 2026, `search`): roughly 0.02%.
**Who disagrees.** Ericsson itself calls it a complement to radar, not a replacement. Caixin reports over $143,550 per mast ([Caixin](https://www.caixinglobal.com/2026-02-12/beijing-orders-telecom-overhaul-to-track-drones-in-lower-skies-102413765.html), 2026-02-12, `search`).
**Best rival explanation.** Equipment makers need a new reason to sell masts, and drone fear supplies it. Trials were already running in China in 2024. New in 2026: a national document, and products offered in the West. No price is public.
**Test.** By 31 Dec 2027, Lockheed/Verizon or Ericsson publicly names at least one paying customer for it, other than a phone company or a trial partner. **Now 30%** (was 50%). Basis: judgement; Ericsson plans wide use only from 2028, and security buyers rarely let themselves be named.
**Watch next.** False-alarm figures (none found), China's 2027 tenders. No commercial launches found in Korea, Japan or the Gulf.

## A3. The digital locks change next, not only the secret messages
**Claim.** US federal guidance now ends new use of today's most common digital keys after 2027, and the unfinished half of the move to quantum-safe codes is proving identity (signatures and website certificates). **Stage:** climbing. **Proposed grade:** B.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Policy | On 30 Dec 2026 the US standards body NIST said elliptic-curve keys under 384 bits, including P-256 and Ed25519, may not be used after 31 Dec 2027 except to check old signatures. This covers signatures and key agreement. In October the plan had been 2030 and 2035. Guidance for federal use, not law for private firms | [NIST](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition); [Linuxiac](https://linuxiac.com/nist-deprecates-ed25519-sets-timeline-for-rsa-retirement/); [The Hacker News](https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html), Dec 2026, `search` |
| Policy | From 1 Jan 2027, new buys for US national security systems must use quantum-safe methods unless exempted | [NSA FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF), `search` |
| Users | 73% of human web connections to Cloudflare hide data the new way, up from 52-60% a year earlier (sources differ). Site identity still uses the old way | [InfoQ](https://www.infoq.com/news/2026/12/cloudflare-radar-2026/), Dec 2026, `search` |
| Product plans | Cloudflare moved its full deadline from 2029 to end-2027. A new compact certificate type (Merkle tree) is due from Let's Encrypt in Feb 2027; Chrome's store for it is planned for Q3 2027 | [Xenospectrum](https://xenospectrum.com/en/cloudflare-quantum-resistant-2027-authentication/); [PostQuantum](https://postquantum.com/security-pqc/chrome-quantum-root-program-merkle-tree-certificates/), Dec 2026, `search` |
| Papers and code | "post-quantum": 1,393 articles (2025), 2,826 (2026); 7 to 36 per 100,000 since 2023. Starred new repositories on the topic: 51 to 176 | OpenAlex; GitHub `topic:post-quantum-cryptography stars:>=5`, `data` |

**Compared with what.** Website identity on quantum-safe public certificates today: close to zero, against 73% for data hiding.
**Who disagrees.** Cryptographer Matthew Green, quoted by Axios, says no public attack breaks DSA (an older method on the same list) at normal sizes. The agencies themselves said on 2 Dec there is no "immediate and widespread threat".
**Best rival explanation.** Caution after undisclosed AI-made code-breaking research, not a proven break. The date could be eased.
**Less noticed consequence [G].** Cards, sensors and car parts with the old method fixed in hardware cannot be updated by software. Sales evidence is thin: SEALSQ, a small maker of such chips, reported about $11m for H1 2026 ([6-K](https://www.sec.gov/Archives/edgar/data/0001951222/000121390026090088/ea030208001ex99-1.htm), `search`). Phones may escape: I recall that recent Apple chips can take the new method by software, but did not check it.
**Test.** By 31 Dec 2027, Chrome's normal release trusts at least one public issuer of the new compact certificates in its full store (the early test phase does not count). **55%** (was 60%, with looser wording). Basis: planned for Q3 2027, and such plans often slip; judgement.
**A wrinkle.** Chrome's planned refusal of P-256 issuer keys from 15 March 2027 sends issuers to larger old methods, which are not quantum-safe either.
**Watch next.** That March change; whether NIST allows exemptions.

## A4. Software makers start waiting on purpose before updating
**Claim.** In 2026 three major tools for fetching new code parts (pnpm, Yarn and Dependabot) changed their normal setting from "newest at once" to "wait one to three days", because poisoned updates are usually caught within days. The idea is years old; the defaults are new. **Stage:** climbing. **Proposed grade:** A, cut to B by the attack.

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Product default | pnpm, a popular JavaScript installer: one-day wait by default since version 11 | Date 2026-04-28 from the npm registry, `data`; default from [lilting.ch](https://lilting.ch/en/articles/pnpm-11-minimum-release-age-default-shai-hulud-defense), `search` |
| Product default | Yarn has had a one-day wait since 4.15.0 (19 May 2026). **npm 12.2.3, the biggest, ships with none**, and so does Bun | Read in both published packages, 2027-01-01, `data` |
| Product default | GitHub's update robot, Dependabot: three days for everyone since 14 July 2026. Security fixes are exempt | [GitHub](https://blog.github.com/changelog/2026-07-14-dependabot-version-updates-introduce-default-package-cooldown/), `search` |
| Code | The setting appears in 58,368 pnpm workspace files out of 212,480 (**27%**; the scout's 39% used a wrong base), though about one in ten of a sample set the wait to zero, and a wait is written in 52,224 Dependabot files out of 389,632 (13%) | GitHub code search, 2027-01-01, `data`; counts are approximate |
| Attacks | On 4 Aug 2026 the ChainDrop worm spread from one package to 433 more within hours, with valid origin stamps | [Unit 42](https://unit42.paloaltonetworks.com/chaindrop-npm-worm-analysis/), Aug 2026, `search` |

**Compared with what.** npm itself has not changed, so most casual installs are still unprotected.
**Who disagrees.** Cal Paterson: waiting makes you a free-rider, safe only because others go first ([summary](https://gigazine.net/gsc_news/en/20260416-dependency-cooldown/), Apr 2026). Kennedy Toomey of Datadog: attackers can simply sleep until the wait ends.
**Best rival explanation.** Fashion after a few loud attacks. Against that, defaults stay unless someone removes them. There is also an opposite pull: a US order of 10 June 2026 demands the worst holes be fixed in **three days** ([CSA](https://labs.cloudsecurityalliance.org/research/csa-research-note-bod-2604-ai-accelerated-patch-mandate-ente/), `search`).
**Test.** By 31 Dec 2027, the latest npm release has a non-zero waiting time by default. **Now 42%** (was 50%). Basis: three other tools switched in 2026, but npm 12 chose not to; judgement.
**Watch next.** The first worm designed to sleep past the wait.

## A5. Open source closes its front door
**Claim.** Well-known free-software projects now block code from strangers, in some cases because AI-written submissions swamp the reviewers. **Stage:** early. **Proposed grade:** B. (Partly about AI.)

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Users, count by the attacker | Of 2,762 active projects with 15,000+ stars, **183 (6.6%)** limit submissions to insiders or switch them off. In the scout's smaller list of 124, about 90 are real software projects; the rest are mirrors or link lists. Among 282 smaller ones (1,000-5,060 stars): 4.3% | GitHub search fields `has_pull_requests`, `pull_request_creation_policy`, 2027-01-01, `data` |
| Product | GitHub added both switches on 13 Feb 2026 | [GitHub](https://blog.github.com/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/), `search` |
| Named cases | On the list: Flask, Requests, Zod, Gradio, Streamlit. Ladybird's public closure came in June 2026 | My count, `data`; [Codenote](https://codenote.net/en/posts/oss-external-pr-shutdown-2026/), 2026, `search` |
| Survey | 59% of maintainers see more submissions; they guess 25% are junk. That guess comes from only 111 people | [Linux Foundation](https://www.linuxfoundation.org/press/new-lf-research-survey-shows-generative-ai-cuts-open-source-coding-time-in-half-but-25-of-incoming-pull-requests-are-considered-ai-slop), 2026-10-20, `search` |
| Papers | Of 1,000 popular projects, 118 had a written AI policy; 78% of those allow AI help | [arXiv 2605.16706](https://arxiv.org/abs/2605.16706), May 2026, `abstract` |

**Compared with what.** 93% of big projects are still open. No count exists from before February 2026, so the rise itself is not measured.
**Who disagrees.** Critics of Ladybird ask if a project that takes no outside code is really open. Most written AI policies allow AI.
**Best rival explanation.** Some of the 124 were never open there: Linux and FFmpeg only mirror their code on GitHub, and others are link lists. The switch is new, so part of the count is old habit made visible.
**Test.** The same count (15,000+ stars, a push in the last seven months, lists included) on 31 Dec 2027 gives 10% or more. **Now 40%** (was 60%). Basis: 6.6% in under 11 months, slowed for early movers; judgement.
**Watch next.** Whether beginners lose this route to public proof of skill, which would also touch `research/REPORT.md` section 12.

## A6. Machine-checked proof leaves the maths department
**Claim.** Lean, a language in which a computer checks every step of a proof, is being funded, and used inside large firms, as a way to check software. No outside paying customer was found. **Stage:** early. **Proposed grade:** B. (Mainly about AI.)

| Kind | Evidence, with period | Source, date, reading mark |
|---|---|---|
| Funding | &Truth: $70m first round, 29 Oct 2026. No investors, customers or test results named. Pramaana: $27m | [Citybiz](https://www.citybiz.co/article/927402/truth-emerges-with-70m-to-mathematically-validate-safety-of-software/); [TechTimes](https://www.techtimes.com/articles/318589/20260617/ai-formal-verification-startup-pramaana-raises-27m-proof-replaces-probability.htm), June 2026, `search` |
| Users | Microsoft uses Lean to check cryptography code for Windows and Linux (being integrated) | [Microsoft Research](https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/), `search` |
| Users | Amazon checks its Cedar permission system against a Lean model before each release | [Lean](https://lean-lang.org/use-cases/cedar/), `search` |
| Papers | A method to verify production cryptography code written in Rust, using Lean | [arXiv 2609.15648](https://arxiv.org/abs/2609.15648), 2026-09-14, `abstract` |
| Papers | "Lean 4" on arXiv: 26 (2024), 83 (2025), **1,474** (2026). Control word "electron": up 21% | arXiv API, all fields, `data` |
| Code | New Lean repositories: 2,911 to 44,756. **With 5+ stars: only 331 to 1,214** | GitHub `language:Lean`, 2025 to 2026, `data` |

**Compared with what.** Lean is 0.20% of new starred repositories, up from 0.075%. That is 2.7 times, not the 10 times in `data/github_words.csv`. Much of the raw rise looks like AI-assisted maths by individuals: in the 40 most recently updated I listed, over half had no stars and most were proofs of maths or physics claims, not software checks. Older rivals did not rise (Rocq 54 to 50, Dafny 5 to 0).
**Who disagrees.** Thomas Hales, who led the Kepler proof, warns against "blind trust": several bugs that let false proofs pass were found in Lean in July and August 2026 ([guest post on Tao's blog](https://terrytao.wordpress.com/2026/10/09/what-mathematicians-should-know-about-the-lean-theorem-proverquestions-of-reliability-and-ai/), 2026-10-09, `search`).
**Best rival explanation.** AI labs use Lean to score maths, and software buyers are few. A proof also shows only that code matches its description, not that the description is right.
**Test.** (The first test, a share above 0.20%, was nearly decided at 93%.) By 31 Dec 2027 a firm built on Lean publicly names a paying customer that is not an AI lab, cloud firm or crypto project. **45%.** Judgement.
**Watch next.** A named paying customer outside AI labs and cloud firms.

## Looked at and rejected
- "Local-first" software (runs on your own computer): starred new repositories rose 804 to 9,498, and 373 to 3,820 with AI words removed. So not only spam, but no sales or user evidence found. Worth another look
- CHERI chips that block memory bugs: first commercial silicon March 2026, £5m raised, over £2m of orders ([EU.vc](https://www.eu.vc/p/sci-semiconductor-raises-5m-to-scale-memory-safe-chips), `search`). Papers flat (28 and 28). Too thin; C at best
- EU Cyber Resilience Act reporting, live since 11 Sept 2026: long announced, widely covered
- EU digital identity wallet: late, and heavily covered
- Indium phosphide shortage (laser material): real, but already a popular share story and part of AI spending
- Ordinary fibre shortage: same reason; used above only for scale
- RISC-V open chip designs: volume server sales not confirmed; old story
- Satellite-to-phone: over 10m users claimed; no longer early
- Glass chip bases: dates keep slipping to 2027-28
- Encrypted-computing chips (Intel Heracles): no product plans
- Governments leaving Microsoft: widely covered; France's order covers plans, not moves
- Lower quantum-computer estimates for breaking RSA: mostly unreviewed papers, widely covered
- Photonic and superconducting start-ups in Asia: no confirmed sales found
