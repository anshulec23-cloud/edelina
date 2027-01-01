# Attack on A-computing.md
Checked 2027-01-01 by an agent that did none of the original work.

**How far to trust this.** About 35 web searches; I saw only search summaries, never the pages (csrc.nist.gov was tried and is blocked). GitHub, OpenAlex, arXiv and npm numbers I pulled again myself (`data`). "My sum" marks my own arithmetic.

## A1. Hollow fibre: stands with corrections, grade B
- **Numbers:** The YOFC award is confirmed by several outlets ([Tencent News](https://news.qq.com/rain/a/20260813A0AHMT00)), but it is a **framework deal with no promised volume**. So 159m yuan (tax included) is a ceiling, not money paid, and only two bids were ranked. "Largest in China" is YOFC's own wording. Relativity's $40m order, announced 19 Aug 2026, appears in many outlets, but all repeat one company release: buyer, contract length and delivery dates are not given. Microsoft's 15,000 km is repeated by [Network World](https://www.networkworld.com/article/4251523/whats-next-for-azure-networking.html), with a plan for ten times more by end-2028. Paper counts match exactly (228, 266, 299). The price and 10% yield also appear as the view of a CRU analyst, [RCR Wireless](https://www.rcrwireless.com/20260727/carriers/hollow-core-fiber-10-years-hkt-superhighyway); MapYourTech is probably not a separate source.
- **Independent?** Yes: a Chinese state carrier and a US cloud firm are unrelated buyers.
- **Old news?** Partly. Microsoft bought the maker Lumenisity in [December 2022](https://blogs.microsoft.com/blog/2022/12/09/microsoft-acquires-lumenisity-an-innovator-in-hollow-core-fiber-hcf-cable/). Chinese carriers already made small purchases in 2025, about 1,262 fibre-km in all. Relativity's order is a "follow-on". New in 2026 is the size.
- **Strongest case against:** CRU expects no price match with normal fibre for ten years and small volumes to 2030.
- **Prediction:** my chance 85%. Microsoft's plan and the carriers' tenders make one more likely. Say whether mixed lots and no-volume frameworks count.
- **Must change:** "moved from trials to paid orders in 2026" should be "orders grew from small lots to tens of millions of dollars". Add "framework, no promised volume". Add Microsoft's tenfold plan and the CRU view.

## A2. Phone masts as drone radar: downgrade, grade C
- **Numbers:** The mast count is out of date. China Mobile's research head said in November 2026 that **over 1,000** are in the live network ([C114](https://m.c114.com.cn/w6544-1321658.html), the only outlet I found). "Over 700" is from about 2025. So 505, 700+, 1,000+ is a real rise, and the total with China Telecom is about 1,200, still roughly 0.02% of base stations (my sum). Paper counts match (544, 1,045, 1,817). The five-ministry text is confirmed from a [government copy](https://www.cac.gov.cn/2026-02/12/c_1772636107182872.htm): sensing is only "small-scale exploration". The 90% goal and Caixin's price I could not check.
- **Who pays?** This is the hole. I found no outside buyer of mast sensing anywhere. In China the phone companies build it themselves. Police tenders I found, such as [Zhoushan, 2.35m yuan](https://www.sohu.com/a/1079503937_122352182), were for ordinary anti-drone gear or did not mention sensing masts.
- **Is the commitment real?** Nokia's contract (13 Nov 2026) is for a **prototype and demonstration**; one source puts the programme at [$50m across 11 winners](https://samsearch.co/government-contracting-news/nokia-federal-wins-dow-rapid-contract-for-5g-and-6g-threat-detection-249449). Ericsson has named no pilot customer or price ([Telecoms.com](https://www.telecoms.com/5g-6g/ericsson-eyes-2028-for-wide-scale-drone-detection-deployments)). Lockheed's price is undisclosed.
- **Old news?** Trials since 2024. New: Western products and the US programme.
- **Prediction:** my chance 30%. Ericsson's wide use is 2028; [Mobile World Live](https://www.mobileworldlive.com/verizon/lockheed-martin-verizon-tap-5g-for-drone-detection/) says Lockheed aims for "select customers" by end-2027; security buyers rarely let themselves be named.
- **Must change:** "starting to be sold" to "starting to be offered". Stage: seed to early. "Priced products in the West" is wrong: no price is public. Update the mast count. Label Nokia a prototype. It could return to B if public-money trials are accepted as commitment.

## A3. The digital locks change next: stands with corrections, grade B
- **The NIST claim is real, and not single-source.** A search summary of NIST's own page, [Accelerating Cryptographic Algorithm Transition](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition), and at least eight other outlets agree. Almost all were written in the last two days and repeat NIST, and nobody here has opened the page.
  - **Date:** 30 December 2026, beside a joint statement by ODNI, ONCD, NSA, CISA and NIST.
  - **What:** all elliptic curves under 384 bits, including P-256 and Ed25519, are deprecated now and **disallowed after 31 Dec 2027**. Checking old signatures stays allowed.
  - **RSA, P-384 and larger:** reported as deprecated after 2028 and disallowed after 2032.
  - **Draft or final?** Presented as in force on a NIST status page that overrides SP 800-131A and IR 8547 (final only on 27 Oct 2026, with 2030 and 2035). I saw no draft label or comment period.
  - **Who is bound?** Reports call it guidance for US federal use. I found nothing making it law for private firms. They feel it through suppliers, product certification and browsers.
- **A correction that matters:** the cutoff covers **both** signatures and key agreement, so NIST did not single out identity. Mixed old-and-new key agreement reportedly stays allowed ([PostQuantum](https://postquantum.com/security-pqc/nist-hybrid-key-exchange-answers/), one outlet quoting a NIST lead). That is why identity is the unfinished part.
- **Other numbers:** 73% is confirmed; "about 60% a year ago" is disputed. Cloudflare's own 2025 review said [52%](https://blog.cloudflare.com/radar-2025-year-in-review/), and some reports say about half. Cloudflare's end-2027 date is confirmed by [The Next Web](https://thenextweb.com/news/cloudflare-post-quantum-2027-project-quantum-leap). Code counts: 51 and 179 (the file says 176; the count moves).
- **Strongest case against:** Chrome's 15 March 2027 ban on P-256 issuer keys sends issuers to P-384 or RSA-3072, which are **not** quantum-safe. The first forced move is to stronger old maths.
- **Old news?** The direction is old; the 2027 clock is four weeks old and heavily covered in the trade press, so "climbing" is near its limit.
- **Prediction:** my chance 68%. Chrome plans a first public phase in [Q1 2027](https://googlechrome.github.io/chromerootprogram/cqrp/faq/) and the full store in Q3. The wording is loose: say whether the first phase counts or only an issuer in the full store (then about 55%).
- **Must change:** add federal scope, "all curves under 384 bits", key agreement included, the NIST link, and 52% to 60% as the starting range.

## A4. Waiting before updating: stands with corrections, grade B
- **The 39% is wrong; it is about 27%.** The scout divided by 148,736. That is the count for files containing the word "packages", not all pnpm workspace files. All such files: **212,480**. So 58,368 is 27% (three identical runs, `data`). Also, in 100 matching files I read, 10 set the wait to **zero** (switched off) and 4 showed only the exceptions list. Dependabot: 52,224 of 404,992 is 13%, confirmed.
- **Other numbers:** pnpm 11 on 28 Apr 2026 confirmed. Yarn's one-day default began in **4.15.0, 19 May 2026**, not 4.19 (4.14.1 has zero; read in the packages, `data`). npm 12.2.3 off: confirmed by other sources.
- **"The normal setting flipped" is too strong.** It flipped in pnpm, Yarn and Dependabot. npm and Bun are off. For Python's pip and uv and Rust's Cargo, I found optional settings only.
- **Old news?** The idea is years old in Renovate (`stabilityDays`). Dependabot offered it in [July 2025](https://github.blog/changelog/2025-07-01-dependabot-supports-configuration-of-a-minimum-package-age/), pnpm in September 2025; the best-known essay is from November 2025. Only the defaults are new, and they are real.
- **Strongest case against:** ChainDrop's bad versions began coming down [within two hours](https://csoonline.com/article/4205276/chaindrop-credential-stealing-worm-infects-over-400-npm-packages.html). That supports waiting one day, but shows fast removal does much of the work. The US three-day order is not a real opposite: it binds federal agencies, for a small top tier of holes (about 1%, per AFCEA), and security fixes skip the Dependabot wait.
- **Prediction:** my chance 42%. npm added only the option in February 2026, and passed over the default in npm 12 (July), a release full of security changes. I found no plan to add it. Easily settled from the package.
- **Must change:** 39% to 27%, the Yarn version, "flipped" to "flipped in three major tools", and the age of the idea. It could regain A if the claim is narrowed this way.

## A5. Open source closes its front door: stands with corrections, grade B
- **Numbers:** I rebuilt the count. The rate holds; the base was incomplete. The scout's list skips whole star bands (about 15,000-16,500, 20,000-23,000 and 30,000-35,000). Full set above 15,000 stars with a push since 4 June 2026: **2,762 projects, 183 limited (6.6%)**. All 124 are still limited.
- **Mirrors and lists?** By my name-and-language sort, about 30 of the 124 are lists, books, prompt or download collections, or have no main language. Linux, FFmpeg, PostgreSQL, Chromium, Blender and Redox are mirrors or work elsewhere. That leaves roughly **90 real software projects** (my sum). Among software-like projects the rate is 5.7%.
- **Rising or always there?** Partly provable. The "insiders only" switch did not exist before 13 Feb 2026, and 150 of the 183 use it, so those were set this year. The 40 that are fully off (7 overlap) include old mirrors. But some insiders-only projects may have refused strangers before. There is no count from before February, so **the rise itself is not measured**.
- **AI as cause?** The survey is right but small: 234 people, 111 for the 25% guess. Ladybird's founder spoke of trust, not of junk. tldraw did blame AI, in January 2026, before the switch. The reason for Flask, Requests or Zod is not shown.
- **Old news?** Widely discussed in tech media since early 2026; the count is new.
- **Prediction:** my chance 40%. Needs 3.4 points more in 12 months, after the keen ones have moved. Fix the test: stars of 15,000 or more, pushed in the last seven months, fixed method, lists included; start at 6.6% of 2,762.
- **Must change:** the base count, "about 90 software projects", "no earlier baseline", and "partly because of AI" marked as shown for some cases only.

## A6. Machine-checked proof leaves the maths department: stands with corrections, grade B (low)
- **Numbers:** Counts match: arXiv 26, 83, 1,474; "electron" up 21%; starred Lean 331 to 1,217; share 0.075% to 0.20%.
- **Who pays?** **No outside paying customer found.** &Truth names no customers, investors or product date. What exists is investor money and own use by large firms. So "is being paid for" is wrong; "is being funded, and used in-house" is right.
- **Evidence the file missed, in its favour:** Microsoft checks [Rust cryptography for Windows and Linux](https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/) with Lean (being integrated). Runtime Verification, a contractor, says the Ethereum Foundation [funds](https://runtimeverification.com/blog/from-rust-source-code-to-mathematical-proof) such work. Axiom raised $200m.
- **How much is hobby or AI maths?** Most of the raw rise: 44,781 new Lean projects, only 1,217 (2.7%) with 5+ stars and 164 with 50+. Of the 60 most starred from 2026, I judge about 20 concern software or hardware checks (from Google, Meta and others); most of the rest are maths proofs. **44% of the year's starred projects came in October-December**, amid a burst of AI maths results.
- **Old news?** Partly. AWS has used Lean for software since 2023.
- **Prediction:** my chance 93%, so it is **nearly decided**. The share was already 0.36% in the last quarter and 0.21% in the third. It also measures maths, not software checks. Better test: "by 31 Dec 2027, a Lean-based firm publicly names a paying customer that is not an AI lab, cloud firm or crypto project": about 45%.
- **Must change:** the claim, the test, the quarterly split, and the missing evidence. If the claim stays "paid for", grade C.

## Worst problems in this file
- **A4: 39% is a wrong number.** The correct share is about 27%, and about one in ten of a sample had switched the wait off.
- **A6: the test is nearly won already and measures the wrong thing;** no paying customer exists in the evidence.
- **A2: no paying buyer, no public price, and an old mast count.** "Sold" means "offered".
- **A3: true and confirmed, but incomplete.** It omits that the rule is for federal use and covers key agreement too. The near-term browser change leads to P-384 or RSA, not to quantum-safe codes.
- **A5: no count from before February 2026,** so the rise is inferred; the sample missed about 890 projects, though the rate is unchanged.
