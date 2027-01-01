# E. Fashion, beauty, food, retail, travel, sport, home, pets, toys
Written 2027-01-01. Searches run: about 50, plus about 130 database calls.

> **Corrected after the attack** (`../attack/E.md`). Chances marked "now" replace the scout's. Final grades are in `../attack/ANSWERS.md`.

**How to read the trade numbers.** I pulled them from Eurostat dataset DS-045409 (EU trade by product code), updated 16 December 2026. Unless stated, each year means **January to October**, so 2026 is compared fairly. "Outside imports" means imports from outside the EU. Query pattern: [Korean skincare example](https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409?format=JSON&freq=M&reporter=EU27_2020&partner=KR&product=3304&flow=1&indicators=VALUE_IN_EUROS&sinceTimePeriod=2025-01); change partner, product and flow for the others (KR = Korea, AE = United Arab Emirates, CN = China, EXT_EU27_2020 = all outside countries, INT_EU27_2020 = inside the EU; flow 1 = imports, 2 = exports).

**A base rate I computed** (`../data/eu_imports_base_rate.py`; re-run by the attacker). Consumer goods, 92 product codes, 30 partner countries, jumps in 2011-2024, full years, markets above €200m, countries reaching at least 10% from under 35%. When a country's share of EU outside imports jumped 3 points or more in a year (144 cases), it rose again the next year 54% of the time and fell back to its old level or lower 6% of the time. Without such a jump, shares rose the next year 47% of the time, and only 24% of jumps were followed by 2 more points. Jumps usually stick, but say little about a further rise. The cases overlap, so this is a rough guide.

Almost every news and company site refused page views here, so those rows are `search` only.

## E1. Korea became the EU's largest outside source of skincare, then of skincare and make-up together
**Claim.** Europe, not the US or China, is now where Korean skincare is growing fastest, and Korea has passed China and the US as the EU's top outside supplier by value: in skincare alone in 2025 (€947m against €768m for the US), and with make-up included in 2026. By weight China still ships more. **Stage:** climbing, close to crowded. **Proposed grade:** B.

| Kind | Evidence, with period | Source, date, mark |
|---|---|---|
| Sales (customs) | EU imports of skincare and make-up (code 3304) from Korea: €562m (2024), €869m (2025), €1,402m (2026). Tonnes rose from 15,300 to 39,700, so this is volume, not price | Eurostat, 16 Dec 2026, `data` |
| Sales (customs) | Korea's share of outside imports: 14.2%, then 19.9%, then 27.7%. October 2026 alone: 32.3%. In 2026 China had €1,055m and the US €796m | Eurostat, `data` |
| Exporter's side | Korean exports to Europe $2.33bn in Jan-Nov 2026, up 98%, per a Kiwoom Securities report. All markets: $13.9bn, up 34% | [Asia Daily](https://asiadaily.org/news/23889/), 26 Dec 2026, `search` |
| Exporter's side | Europe passed North America as a destination | [Seoul Economic Daily](https://en.sedaily.com/finance/2026/07/30/europe-becomes-k-beautys-new-stage-as-exports-surpass-north), 30 Jul 2026, `search` (headline) |
| Policy | Stricter EU allergen labels for new products from 31 July 2026; new EU packaging rules from 12 August 2026 | [Cello Square](https://www.cello-square.com/en/blog/view-1915.do), [Epreurep](https://epreurep.com/sellers-hub/korea/selling-korean-cosmetics-in-the-eu/), `search` |

**Compared with what.** Most EU cosmetics trade is between EU countries. Counting that too, Korea is about 6.9% of import value in January-September 2026.
**Correction to a published claim.** A newsletter citing the Korean trade agency says Korea took first place [in 2025 with 21.7%](https://www.saintclair.markets/p/k-beauty-now-leads-europes-import). My full-year 2025 figures give 20.3%, just behind China (€1,070m against €1,089m). First place came in 2026.
**Who disagrees.** French beauty firms are ["getting cold feet"](https://www.theparliamentmagazine.eu/news/article/europes-kbeauty-boom) about the boom (`search`). No named analyst predicting a European fall was found.
**Best rival explanation.** Part of the jump may be a change of route. The EU put a [€3 duty on small parcels](https://www.euronews.com/2026/07/01/eu-slaps-3-duty-fee-on-shein-temu-and-aliexpress-imports) from 1 July 2026, which rewards bulk shipping to EU warehouses, and bulk may be recorded more fully than parcels. Imports into the Netherlands, a warehouse hub, went from €119m to €316m. Against this, Korea's share still rises from 21.3% to 27.2% with the Netherlands left out, and growth sped up in April, before the duty. Estonia, with 1.4m people, went from €19m to €123m in two years, so country figures show where goods land, not where they sell. No shop-sales figure was found.
**Test.** Korea supplies at least 30% of EU outside imports of code 3304 for all of 2027 (Eurostat, by March 2028). **Chance 65%.** Basis: the May-October 2026 months were 27-32%; the base rate for a further rise is only 54%.
**Watch next.** Unsold stock in Dutch and Polish warehouses; EU safety recalls; the same pattern in hair care (Korea €17m to €33m, Japan €5m to €17m, both still tiny).

## E2. Low-priced Gulf perfume took a quarter of EU outside imports, and has levelled off
**Claim.** The United Arab Emirates went from a minor to the largest outside supplier of perfume to the EU in about three years, though its share has been flat since late 2025. **Stage:** crowded, levelling off. **Proposed grade:** B, cut to C by the attack: by weight its share slipped in 2026 (30.9% to 30.2%).

| Kind | Evidence, with period | Source, date, mark |
|---|---|---|
| Sales (customs) | EU perfume imports (code 3303) from the UAE: €51m (2021), €101m (2023), €201m (2024), €377m (2025), €472m (2026) | Eurostat, `data` |
| Share | 7.0% of outside imports in 2021, 16.2% in 2024, 24.4% in 2025, 28.2% in 2026. US 2026: €304m; UK: €278m | Eurostat, `data` |
| Price | About €20 a kilo, against €36 for US and €53 for UK perfume. That fits cheap brands better than re-exported luxury | Eurostat, `data`, my reading [G] |
| Shops | Boots (UK) added 26 Middle Eastern fragrances, from £14.99 | [Grazia](https://graziadaily.co.uk/beauty-hair/fragrance/the-best-arabian-perfumes/), Jun 2026, `search` |
| Shops | One in six perfume bottles sold by Swiss web shop Galaxus in 2025 was from Dubai brand Lattafa. But it was already about 15% in [autumn 2024](https://www.galaxus.ch/en/page/lattafa-trumps-versace-as-arabian-fragrance-trend-wafts-over-europe-34388), so the jump came in 2022-24 | [Inspired by Luxury](https://inspiredby.luxury/en/duftzwillinge-die-erschwingliche-revolution-oder-nur-ein/), `search` |
| Sales estimate | Arabian fragrance sales in Brazil up 286% in 2025 | [Euromonitor](https://www.euromonitor.com/article/the-rise-of-arabian-fragrances-from-regional-tradition-to-global-opportunity), `search`, estimate |

**Compared with what.** Including trade inside the EU, UAE perfume is about 4.7% of import value in January-September 2026.
**Who disagrees.** Critics call many of these scents "dupes" (look-alikes). One report says [courts have been weighing in since 2025](https://inspiredby.luxury/en/duftzwillinge-die-erschwingliche-revolution-oder-nur-ein/). The price-comparison site idealo saw Arabic-perfume demand in Spain up only 13% in a year (reported by IPMARK, 20 March 2026; `search` summary, page not opened).
**Best rival explanation.** The UAE is a trading hub, so some goods may be other countries' brands passing through; customs data cannot name brands. About 46% enters through the Netherlands and may be shipped on.
**What weakens it.** The monthly share was 31% in November 2025 and 27% in October 2026. May 2026 imports (€32m) dipped during the Hormuz crisis, then recovered. The easy growth may be over.
**Test.** The UAE's share of EU outside imports of code 3303 is higher in all of 2027 than in all of 2026. **Chance now 45%** (was 50%). Basis: base rate 54%, lowered for the plateau, raised for shipping returning to normal.
**Watch next.** Trademark rulings; large perfume groups launching at €15-30; Spain (€2m to €12m).

## E3. Clothes that cool the wearer are becoming ordinary work and everyday wear, led by Japan
**Claim.** Heat rules for employers and hotter summers are turning fan jackets, chilled vests and heat-blocking fabric into a mass product in Japan, and similar rules are spreading. **Stage:** climbing in Japan, seed to early elsewhere. **Proposed grade:** B for Japan, C for the rest of the world.

| Kind | Evidence, with period | Source, date, mark |
|---|---|---|
| Company plan | Workwear chain Workman planned 7.6m heat items worth ¥29.8bn for 2026 | [WWD Japan](https://www.wwdjapan.com/articles/2381964), 2026, `search` |
| Share | That is 12.5% of its forecast sales across all stores | [Kabu-ken](https://kabu-ken.com/analysis/workman-heat-wear-share-7564/), `search`, analyst sum |
| Company plan | Electrically chilled vests: 250,000 planned for 2026, ¥5bn, about 2.5 times 2025 | [ITmedia](https://www.itmedia.co.jp/business/articles/2606/12/news016.html), 12 Jun 2026, `search` |
| Policy, in force | Japan: since 1 June 2025 employers must act when long work is done above 31°C, or 28°C on a heat index, with penalties | [WEF](https://www.weforum.org/stories/2025/09/japanese-companies-adapting-workplace-heat-risks/), Sep 2025, `search` |
| Policy, in force | Korea: legal break duty at a felt 33°C. Italy: 18 of 20 regions banned midday outdoor work on high-risk days in 2025. Colorado signed a law on 4 June 2026 | [Xylolabs](https://xylolabs.com/en/blog/summer-heat-illness-prevention), [Ius Laboris](https://iuslaboris.com/insights/extreme-heat-at-work-is-there-a-maximum-working-temperature/), [Reed Smith](https://www.reedsmith.com/articles/colorado-expands-extreme-temperature-protections-to-all-workers/), `search` |
| Need | Japan's workplace heat casualties: 1,803 in 2025, a record, up 43%. Deaths fell 39% to 19 | [JILPT](https://www.jil.go.jp/kokunai/blt/backnumber/2026/07/kokunai_02.html), Jul 2026, `search` |
| Papers | "Cooling vest" papers: 21 in 2024, 20 in 2025, 31 in 2026. Tiny, so research is not leading this | OpenAlex, `data` |

**Compared with what.** One chain, one country. Estimates of Japan's fan-wear market run from ¥40bn to ¥100bn and disagree too much to use.
**Who disagrees.** Some Japanese firms answer heat with [shorter hours, not more gear](https://world.storm.mg/articles/1156582). Scientists also dispute when fans help. In 300 work trials, moving air above 35°C was [useless or harmful when humidity was under 50%](https://link.springer.com/article/10.1007/s00484-021-02212-y) (Nov 2021, `abstract`). Yet a test on nine men at 40°C and 50% humidity found a fan jacket [slowed the rise in body temperature](https://link.springer.com/article/10.1038/s41598-021-00655-2) (Oct 2021, `abstract`). Dry, very hot places such as the Gulf may therefore need chilled vests instead.
**Best rival explanation.** Record heat in 2025, not the law. A cool June 2026 points that way: with the law in force, Workman's same-store sales fell 8.8% ([Fashionsnap](https://www.fashionsnap.com/article/2026-07-06/monthly-achievement-26-june/), `search`). Much of the range is everyday clothing. Also, fan jackets are old ([2004](https://www.wipo.int/en/web/ip-advantage/w/stories/kuchofuku-cooling-fashion)), and the laws mostly require rest, water and monitoring, not clothing. Workman's total includes simple sun-blocking wear.
**What is missing.** The 2026 figures are plans. The only actual found is for April-June 2025, when Workman's fan-wear sales rose about 30% ([Travel Watch](https://travel.watch.impress.co.jp/docs/news/2101942.html), `search`); Workman's November 2026 investor deck was blocked here.
**Test.** (Replaced by a nearer one.) Workman's published heat-wear plan for the 2027 season is at least ¥33bn, about 10% above 2026; settle by 31 May 2027; void if no comparable figure. **Chance 60%.** Judgement.
**Watch next.** Actual 2026 sales; a final US federal heat rule (none as of May 2026); tenders naming cooling vests.

## E4. Europe's old clothes are losing their value just as law pushes more into reuse
**Claim.** Used clothing used to pay for its own collection. It no longer does, and new EU rules add supply and limit exports before producer money arrives in 2028. **Stage:** early (as a change in who pays). **Proposed grade:** B.

| Kind | Evidence, with period | Source, date, mark |
|---|---|---|
| Price | EU used-clothing exports (code 6309) earned €0.95 a kilo in 2013, €0.82 in 2023, €0.63 in 2025 and €0.64 in Jan-Oct 2026. 2025 was the lowest full year since at least 1999. Leaving out the UAE, the price still fell in 2026, from €0.69 to €0.66 | Eurostat, `data` |
| Trade | Exports to the UAE, a sorting hub, fell from 161,000 to 58,000 tonnes in 2026. Pakistan rose from 183,000 to 209,000 at only €0.16 a kilo | Eurostat, `data` |
| Price | German cities' association: €10-30 a tonne for collected clothes, against €250-600 before. The town of Eschweiler: about zero | [ZfK](https://www.zfk.de/entsorgung/alttextilien-in-der-krise-vku-fordert-herstellerverantwortung), [Eschweiler](https://rat.eschweiler.de/bi/vo0050.php?__kvonr=12329), `search` |
| Firms | Sorter Soex filed for insolvency in Oct 2024, Texaid's German arm in mid-2025. Traders in Germany estimate that up to 30% of collection bins are gone, and some speculate 40% (Feb 2026) | [EUWID](https://www.euwid-recycling.com/news/business/texaid-deutschland-files-for-insolvency-170625/), the bin figure is EUWID's, seen only in a `search` summary |
| Law, in force | EU countries must collect textiles separately since 1 January 2025. This is the main source of new supply | Added by the attacker, `../attack/E.md` |
| Law, in force | Large firms may not destroy unsold clothes from 19 July 2026 | [European Commission](https://environment.ec.europa.eu/news/ban-destruction-unsold-clothes-and-shoes-enters-application-2026-07-17_en), 17 Jul 2026, `search` |
| Law, dated | Textile **waste** may go only to listed non-OECD countries from 21 May 2027. Producer-pays schemes are due by 17 April 2028 | [Sustain20](https://www.sustain20.com/export-used-clothing-waste-shipment-regulation/), [Brubru](https://brubru.beresol.eu/eucanon/2025-1892_wfd_textiles/), `search` |

**Compared with what.** The EU exports about 1.3m tonnes a year. Volume fell 7.3% in January-October 2026, mostly through the Gulf crisis.
**Who disagrees.** The Commission adopted the country list on [15 December 2026](https://www.brusselstimes.com/2453518/25-non-oecd-countries-cleared-for-eu-non-hazardous-waste-as-ban-looms). [One site](https://www.karmactive.com/eu-textile-waste-exports-15-non-oecd-countries-approved-2027) counts about 15 places cleared for textiles, including India and Pakistan (not confirmed), so the May 2027 shock may be mild. Sorted wearable clothes are not "waste", so they are not covered.
**Best rival explanation.** Cheap new clothes and the Gulf shipping crisis, not EU law. I think the price fall is indeed mostly older than the laws; the laws decide who pays next. The collectors' crisis itself has been reported since 2024, so only the timing gap is new.
**Test.** (The first test, below €0.70, was nearly decided at 90%.) The average value of EU exports of code 6309 in all of 2027 is below the 2025 record low of €0.632 a kilo. **Chance 45%.** Judgement.
**Watch next.** Cities paying for collection; Germany's textile law; fees per garment.

## E5. Replacing synthetic food dyes is now real revenue
**Claim.** The US dye story is widely known. Less noticed: conversion has begun to show in sales and exports, while the rules behind it are weaker than headlines suggest. **Stage:** climbing. **Proposed grade:** B.

| Kind | Evidence, with period | Source, date, mark |
|---|---|---|
| Sales | Colour maker Sensient: colour revenue $210.3m in Q3 2026, up $32.2m (18%), mainly from natural-colour switching | [Company results, SEC](https://www.sec.gov/Archives/edgar/data/0000310142/000114036126041223/ef20084537_ex99-1.htm), Oct 2026, `search` |
| Sales | Switching brought about $30m in Q3 and $75m in total so far; target is an extra $1bn a year by end-2028 | [Investing.com](https://www.investing.com/news/company-news/sensient-q3-2026-slides-natural-color-growth-drives-margin-expansion-93CH-4989600), `search` |
| Investment | Up to $250m for natural-colour capacity | [Food Dive](https://www.fooddive.com/news/sensient-natural-colors-investment-artificial-dyes/817934/), `search` |
| Trade | EU exports of natural colours (code 3203) to the US: €59.7m (2025), €91.6m (2026), up 53% | Eurostat, `data` |
| Policy | US food makers must stop using Red No. 3 by 15 January 2027; food made earlier may still be sold. Ending the other dyes is voluntary under federal rules, but several states ban them in school meals | [Label Lookout](https://www.labellookout.com/blog/which-food-dyes-are-being-phased-out-2026) and [FDA pledge tracker](https://www.fda.gov/food/color-additives-information-consumers/tracking-food-industry-pledges-remove-petroleum-based-food-dyes), `search` summary; I could not see which page gave the date |

**Compared with what.** That €91.6m only returns to the 2021 level (€93.1m), and tonnes are still a third lower (4,400 against 6,700). The $75m so far is under a tenth of the $1bn target.
**Who disagrees.** The colour makers' own trade body won a court order on 23 December 2025 [pausing West Virginia's ban](https://nationalaglawcenter.org/preliminary-injunction-halts-enforcement-of-west-virginias-food-dye-ban/), though its school-meal rule stands.
**Best rival explanation.** One-off restocking before the 2027 dates. Sensient also gains from talking up scarcity: the supply warnings are mostly its own. One report says China supplies about [75% of imported gardenia blue](https://www.foodnavigator.com/Article/2026/09/01/us-food-dye-phase-out-puts-natural-color-supply-chain-under-pressure/).
**Test.** (The first test, $231m, was too easy at 82%.) Sensient's colour revenue in Q3 2027 is at least $250m, 19% above Q3 2026. **Chance 45%.** Basis: growth is 18% now.
**Watch next.** FDA decisions on beet, spirulina and gardenia colours; brands that switch back.

## E6. Finished Chinese ice cream is appearing in European freezers
**Claim.** China went from almost none to more than a tenth of the EU's outside ice-cream imports by value (about 5% by weight) in a year. **Stage:** seed, possibly a fad. **Proposed grade:** C.

| Kind | Evidence, with period | Source, date, mark |
|---|---|---|
| Sales (customs) | EU imports from China (code 2105): €0.1m (2024), €4.8m (2025), €37.0m (2026). Germany took €28.6m | Eurostat, `data` |
| Price | €8.69 a kilo, against €3.84 for all outside imports: a premium novelty, not cheap bulk | Eurostat, `data` |
| Exporter's side | China's ice-cream exports were $133m in 2025. Germany was the only European country in its top five | [OEC](https://oec.world/en/profile/bilateral-product/ice-cream/reporter/chn), `search` |
| Shops | A German chain, Kaufland, sells mango-, lemon- and peach-shaped frozen desserts, and so do Aldi Nord and Rewe. Their origin was not confirmed | [kaufDA](https://www.kaufda.de/insights/frozen-dessert-fruechte-bei-kaufland-der-eis-trend-von-kikis-kitchen/), `search` |

**Compared with what.** 11.6% of outside imports, but only about 1% once trade inside the EU is counted.
**Who disagrees.** None found; I found no coverage of this trade shift.
**Best rival explanation.** A social-media fad for fruit-shaped ice cream [since 2024](https://en.wikipedia.org/wiki/Propitious_Mango_ice_cream). September-October 2026 imports were €2.5m, below €3.9m a year earlier.
**Test.** EU imports of code 2105 from China are higher in all of 2027 than in all of 2026. **Chance now 30%** (was 35%). Basis: the autumn fall, and how viral foods usually go (judgement).
**Watch next.** March-June 2027 shipments; European copies.

## Looked at and rejected
- Robot lawnmowers: EU imports of electric mowers from China went from €463m (2024) to €1,210m (2026), but the code mixes types, buyers stocked up before a possible duty due by 19 January 2027, and it is well covered.
- Matcha: EU tea imports from Japan tripled from 2024 to 2026, but have been flat at about €10m a month since October 2025, and it is widely known.
- Whey protein shortage: real (prices up about 250% in a year by June 2026), but covered by major news in June 2026.
- Padel rackets: EU imports €180m in 2026 against €157m at the 2022 peak. A recovery, not new.
- Non-alcoholic beer: EU exports €249m, the same as 2023. Not rising by this measure.
- Textile-to-textile recycling: plants still mostly await final investment decisions; announced is not built.
- Digital product passports for clothes: law planned for late 2027, use about 2029. Too early to test.
- First new US sunscreen filter in over 20 years (bemotrizinol, allowed from 9 August 2026): real, but one supplier has 18 months of exclusivity and no sales data was found.
- Dog lifespan pill (LOY-002): no approval found.
- Weight-loss implant for cats: trial results not found.
- African fashion exports: the US trade deal's extension to 2028 passed Congress, but signing was not confirmed; EU data shows only small gains.
- Raw shea export ban in Nigeria: law extended to February 2027, but no processing or export results found.
- Lower-purity gold jewellery in India: rule changed in July 2025; no sales share found.
- Blind-box toys and women's sport: already widely covered; not searched in depth. EU toy imports from China are flat (€5.15bn, €5.12bn).
- Live shopping (Whatnot, $8bn in half of 2026), Hyrox fitness races and China's visa-free tourism: large and already widely reported.
- Smaller restaurant portions: real menu changes, already mainstream news, mixed sales evidence.
- PFAS-free clothing: laws in force in France and Denmark, but no data on what replaces it.
- Chinese used-clothing exports to Africa: $654m in 2024, but no later trend data could be reached (UN trade data blocked here).
- Allulose and sweet proteins: approvals move slowly; no volume data found.
