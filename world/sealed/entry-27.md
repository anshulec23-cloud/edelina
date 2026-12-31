# Entry 27: Human health and social work

- ISIC Rev. 4 codes covered: Q86 (hospitals, doctors, dentists, other health care), Q87 (residential care) and Q88 (social work without accommodation, including child day care); left to other entries: medicines and medical devices (entry 09), health insurance (entry 23), health ministries (entry 25), medical schools (entry 26), software firms (entry 22)
- Written on: 2026-12-31 by Claude (model version in the commit message)
- Status: draft

Neutral description. Every row names a source by its ID in section 8, the period, and a range. Where only one figure was found, the
range is an estimate and the assumption is stated. Worldwide health spending figures also include medicines and administration, so they are wider than Q86-Q88.

## 1. Money flow

Money comes from taxes, social insurance, private insurance, patients' own payments and aid. It goes to hospitals, clinics and care homes, which spend
it mostly on staff, medicines and equipment. The mix differs strongly between rich and poor countries. Margins of hospitals differ widely by country and owner.

| ID | Claim | Range and unit | Period and region | Source | Confidence, and why | What would change it |
|---|---|---|---|---|---|---|
| C1.1 | Health spending is about a tenth of the world economy. It fell in real terms in 2022, the first fall since 2000, after high pandemic spending. | US$9.5-10.1 trillion (WHO reported 9.8; the range is an estimate for revisions); 9.9% of world GDP, compared with 10.3% in 2021 | 2022, world | S1 | Medium: WHO figure reported by news; a total for a later year was not found | WHO totals for 2023 and 2024 |
| C1.2 | Government spending per person differs by a factor of several hundred between rich and poor countries. | About US$2,814 in high-income and US$9 in low-income countries, or 300 times as much (roughly 280-330 is an estimated range for rounding of the small figure) | 2024, world by income group | S2, S3 | Medium: two reports of the same WHO publication, extracts only | Adjusting for prices, which would narrow the gap |
| C1.3 | Patients' own payments are the main source of money in many poorer countries, and they push people into hardship. The share of people affected has fallen since 2000. | Main source in 30 low- and lower-middle-income countries, and over half of spending in 20 of them; 2.1 billion people, or 26%, in financial hardship in 2022, down from 34% in 2000 | 2000-2022, world | S4, S5 | High: two WHO pages read in full, based on household surveys | New surveys after the 2025 aid cuts |
| C1.4 | Rich countries spend a larger share of income on health, and the United States is far above the rest. | OECD average 9.3% of GDP, about US$6,000 per person adjusted for prices; United States 17.2% and US$14,885 | 2024, OECD | S6, S7 | Medium: official figures seen as extracts; 2024 is partly provisional | Final national accounts |
| C1.5 | Hospital margins are thin or negative in some rich countries. Sources for Germany disagree strongly because they ask different hospitals and count differently. | United States median about 1.1-1.7% (2025-2026); Germany: 50-75% of hospitals had a loss in 2024 | 2024-2026, United States and Germany | S8, S9, S10 | Medium: the direction is clear; the German sources include the hospitals' own lobby group, which has an interest in showing losses | Published accounts of all hospitals |
| C1.6 | Large private hospital chains in India report much higher margins than those above. They are not typical of all hospitals in the country. | Operating margin 20-21% expected, before interest, tax and depreciation as Indian rating agencies usually report it (this reading is an assumption) | Financial years 2026-2027, India | S11 | Low: a rating agency's forecast for a group of large firms, extract only, and not comparable with C1.5 | Audited accounts, or price controls |

## 2. Investment

| ID | Claim | Range and unit | Period and region | Source | Confidence, and why | What would change it |
|---|---|---|---|---|---|---|
| C2.1 | Investment in buildings and equipment is a small part of health spending in OECD countries. | About 0.6% of GDP a year on average, from 0.4-0.5% in France, Italy and the United Kingdom to 0.8-0.9% in the United States and Japan | Average for 2021-2024, OECD | S12 | Medium: official figures seen as an extract; leased buildings may be missing | Counting leases and private finance deals |
| C2.2 | Health aid fell sharply in 2025. Two respected sources differ on the size of the fall because they count different things. | US$39.1 billion in 2025, down more than 20% (IHME); the same subject is also described as a 12% cut in wider funding; a further fall of about 5% in 2026 | 2024-2026, world | S13, S14 | Medium: preliminary estimates, extracts only | Final donor reports |
| C2.3 | In the poorest countries, governments did not fill the gap left by aid. | Combined government and aid money per person fell 7.7% in low-income and 3.2% in lower-middle-income countries in 2025; World Bank projection to 2031 of -9.2% and +9.0% | 2024-2025 estimated, 2031 forecast | S15 | Medium: World Bank page read in full; the forecast assumes that health keeps its share of budgets | Governments giving health a larger share |
| C2.4 | Private hospital chains in India plan large numbers of new beds, but these are small beside the existing stock. | 34,000 beds by 18 chains by 2030 for about 400 billion rupees (ICRA), or 22,000 beds by 13 chains by 2029 for about 350 billion rupees (CareEdge); the ICRA figure equals about 2.3-2.5% of private capacity | Plans for financial years 2026-2030, India | S16, S17 | Medium: two rating agencies with different samples; these are plans, not built beds | Delays, higher interest rates or price rules |
| C2.5 | Venture money for digital health in the United States rose in 2025, but a few very large deals explain the rise. | US$14.2 billion in 2025, up 35%; US$7.4 billion in the first half of 2026; deals above US$100 million were 42-45% of the money | 2025 to mid-2026, United States | S18, S19 | Medium: one investor's count, which has an interest in the sector; other regions not covered | Counts from other providers |

## 3. Bottlenecks

| ID | Claim | Range and unit | Period and region | Source | Confidence, and why | What would change it |
|---|---|---|---|---|---|---|
| C3.1 | Access to services improved after 2000, but progress has slowed. | WHO index of service coverage 54 in 2000 and 71 in 2023 (out of 100); about 4.6 billion people not fully covered; yearly progress since 2015 is one third of the earlier pace | 2000-2023, world | S5 | High: WHO page read in full; the index is a simplification | A change in how the index is built |
| C3.2 | Government money: spending in poor countries is far below what the World Bank considers the minimum for basic services. | Less than one third of the US$60 per person benchmark in low-income countries, and about half of the US$90 benchmark in lower-middle-income countries | 2024, low- and lower-middle-income countries | S15 | Medium: read in full; the benchmark is a judgement about what a basic package should contain | A different basic package |
| C3.3 | Money to hire staff: in Africa many trained health workers have no health job, although services lack staff. | About 27% (WHO Africa) to 33% (a consultancy) of trained health workers | About 2022-2024, Africa | S20, S21 | Medium: two sources agree roughly; definitions of "unemployed" are weak | Payroll and graduate records by country |
| C3.4 | Waiting lists: planned operations wait months in several rich countries. Waiting has fallen or stayed level in many of them since 2022. | England: about 7.25 million waiting cases in January 2026 (7.1-7.7 million is an estimated range for mid-2024 to mid-2026); the list fell 3.3% between June 2024 and August 2026 | 2022-2026, Europe | S22, S23, S24 | Medium: official data quoted by researchers; countries count differently | More staff, or changes in counting rules |
| C3.5 | Outcomes differ greatly between places, which shows where services do not reach people. Progress continued up to the latest data. | Maternal deaths per 100,000 births: 197 worldwide in 2023, down from 228 in 2015; 346 in low-income and 10 in high-income countries | 2015-2023, world | S25 | High: UN report read in full; figures for poor countries are modelled with wide error margins | Better birth and death registration |

## 4. Shortages

| ID | Claim | Range and unit | Period and region | Source | Confidence, and why | What would change it |
|---|---|---|---|---|---|---|
| C4.1 | Workers: WHO projects a worldwide shortage by 2030. This is a model that compares countries with a fixed staffing level. It is not a count of vacancies. Earlier editions gave different totals. | 10-11.1 million health workers in 2030; an older forecast gave 18 million, and the estimate for 2020 was 15 million | Model for 2030, published 2022-2025, world | S26, S27 | Medium: a peer-reviewed study read in full, plus a WHO report seen as an extract; the result depends on the staffing level chosen | A different staffing level, or new data on numbers of workers |
| C4.2 | Workers: the shortage of nurses is shrinking worldwide, but it is moving towards Africa and the Eastern Mediterranean. | 6.2 million in 2020, 5.8 million in 2023 and 4.1 million projected for 2030, of which about 70% in those two regions; 29.8 million nurses in 2023 | 2020-2023 estimated, 2030 projected, world | S28 | High for the direction, because WHO pages were read in full; medium for the projection | Higher demand, or nurses leaving the job |
| C4.3 | Workers: long-term care needs more staff as populations age, and the number of staff has not kept pace. | OECD average flat at about 5 care workers per 100 people aged 65 and over between 2013 and 2023; share of all jobs would need to rise by about 0.6 percentage points (about a third) within ten years | 2013-2023, and forecast, OECD | S29, S30 | Medium: official figures seen as extracts; the forecast assumes today's way of giving care | More family care, or labour-saving equipment |
| C4.4 | Workers: Japan's government expects too few care workers. The forecast was lowered compared with the previous one. | About 250,000 too few in fiscal 2026 and 570,000 in fiscal 2040; 2.15 million at work in fiscal 2022 and 2.72 million needed | Government forecast reported in December 2024, for fiscal 2026 and 2040, Japan | S31 | Medium: official forecast reported by news media | More foreign workers, or fewer people needing care |
| C4.5 | Workers: OECD reports say that many member countries lack child care staff and that pay and conditions are the main causes. | No figure found that can be compared across countries | 2020-2026, OECD | S32 | Low: surveys and reports, extracts only, no count | Vacancy data by country |

## 5. Entry barriers

| ID | Claim | Range and unit | Period and region | Source | Confidence, and why | What would change it |
|---|---|---|---|---|---|---|
| C5.1 | Entry as a health worker: a licence is needed, and foreign training is often not recognised quickly. Canada's census shows the effect. | 90% of doctors born and trained in Canada worked as doctors, compared with 36% of those born and trained abroad | 2021, Canada | S33 | Medium: official census quoted by the OECD, extract only; some may have chosen other work | Faster recognition, which some countries have started |
| C5.2 | Even so, many workers cross borders, and rich countries rely on them more than before. | Foreign-trained doctors 20% of all doctors in OECD countries in 2023, up from 16% in 2010; 23% of nurses in high-income countries are foreign-born; in Europe foreign-trained doctors rose 58% and nurses 67% between 2014 and 2023 | 2010-2023, OECD and Europe | S33, S28, S34 | High for the direction: several official sources agree, two read in full | Stricter visas, or limits set by home countries |
| C5.3 | Entry as a provider: in much of the United States a new hospital or care home needs an official statement that it is needed. A review finds that this limits entry; it finds mixed effects on prices and no gain in quality. | About 33-38 states have some form of this rule (38 in the Iowa study; the lower end is from an article saying "about two thirds" of the states) | 2024-2025, United States | S35, S36, S42 | Medium: a review of many studies and a state report, extracts only | Further repeals, as in South Carolina |
| C5.4 | Capital: a hospital bed is expensive, even in a middle-income country. | About 12-16 million rupees per new bed in large Indian chains (my calculation from the two plans in C2.4) | Plans for 2026-2030, India | S16, S17 | Low: a simple division; plans mix new buildings and extensions | Project-level costs |
| C5.5 | Customers: where most patients pay for themselves, a new provider depends on people who can afford little. Where the state pays, a new provider depends on a contract. | Over 50% paid by patients in 20 countries; at the other end, 10% or less in some high-income countries (estimate; the exact low end was not checked) | 2022, world | S4 | Medium for the high end, read in full; low for the low end, which is an estimate | Data by country |

## 6. Emerging technology

| ID | Claim | Range and unit | Period and region | Source | Confidence, and why | What would change it |
|---|---|---|---|---|---|---|
| C6.1 | Early sales to common use: regulators have allowed many devices that use artificial intelligence, mostly for reading medical images. Being allowed does not mean being used, or that patients do better. | 1,430 devices up to the end of 2025 and more than 1,600 by September 2026; about 75-77% are for radiology | 1995-2026, United States | S37, S38 | Medium: the regulator's own list, seen as an extract; actual use is unknown | Data on use in hospitals |
| C6.2 | Large trial finished: a Swedish trial of artificial intelligence in breast screening found results no worse than two human readers. The lower rate of missed cancers was not statistically certain. | Cancers found between screenings 1.55 compared with 1.76 per 1,000 women (ratio 0.88, from 0.65 to 1.18); 44% less reading work in the earlier interim report | Results published 2023 and 2026, Sweden | S39 | Medium: randomised trial, seen as an extract; one country, one machine type and one program | Trials in other countries |
| C6.3 | Early sales: programs that write notes from the conversation with the patient save a little time. Some tools showed no effect. | From no significant change to about 22 minutes a day saved (0.36 hours, range 0.17-0.55) or 9.5% of note-writing time | Trials in 2024-2026, United States | S40, S41 | Medium: two randomised trials, one read in full; small groups and short periods | Longer trials, and trials outside the United States |
| C6.4 | Money is moving to such tools faster than evidence. | 54% of United States digital health venture money went to firms using artificial intelligence in 2025, up from 37% in 2024 | 2024-2025, United States | S18 | Medium: one investor's labels; it stopped using the label in 2026 because nearly all firms now claim it | A stricter definition |

## 7. Gaps

- No worldwide total for health spending in 2023 or 2024 was found, although WHO updated its database in December 2025 and published a new report in
  December 2026. That report's own pages could not be read here.
- No figures were found that isolate Q86, Q87 and Q88 worldwide, either for money or for workers.
- Social work and child day care are thinly covered. No worldwide spending figure was found.
- China's hospitals and care homes are missing. Searches gave no usable figure. Latin America and the Middle East appear only in averages.
- Hospital margins could be compared only for the United States, Germany and India, with different definitions.
- Medicine shortages, medical equipment and drug prices belong to entry 09.

## 8. Sources

| ID | Publisher and title | Published | Accessed | Read as | Kind | URL |
|---|---|---|---|---|---|---|
| S1 | The Star, First decline in global health spending since 2000: WHO | 2024-12-13 | 2026-12-31 | extract | news | https://www.thestar.com.my/news/world/2024/12/13/first-decline-in-global-health-spending-since-2000-who |
| S2 | India Blooms, Just $9 per person: WHO warns of health funding crisis in poor nations | 2026-12 | 2026-12-31 | extract | news | https://www.indiablooms.com/health/just-9-per-person-who-warns-of-massive-health-funding-crisis-in-poor-nations/details |
| S3 | WAM, High-income countries spend over 300 times more on health per person than low-income countries | 2026-12 | 2026-12-31 | extract | news | https://www.wam.ae/en/article/c3p58jx-high-income-countries-spend-over-300-times-more |
| S4 | WHO, New WHO report reveals governments deprioritizing health spending | 2024-12-12 | 2026-12-31 | full | official | https://www.who.int/news/item/12-12-2024-new-who-report-reveals-governments-deprioritizing-health-spending |
| S5 | WHO, Universal health coverage fact sheet | undated; data to 2023 | 2026-12-31 | full | official | https://www.who.int/news-room/fact-sheets/detail/universal-health-coverage-(uhc) |
| S6 | OECD, Health at a Glance 2025: Health expenditure per capita | 2025-11 | 2026-12-31 | extract | official | https://www.oecd.org/en/publications/health-at-a-glance-2025_8f9e3f98-en/full-report/health-expenditure-per-capita_affe6b0a.html |
| S7 | OECD, Health at a Glance 2025: United States country note | 2025-11 | 2026-12-31 | extract | official | https://www.oecd-ilibrary.org/en/publications/health-at-a-glance-2025_15a55280-en/united-states_3517f35e-en.html |
| S8 | Kaufman Hall, Hospitals face 2026 with new normal of rising expenses | undated in extract; data for 2025 | 2026-12-31 | extract | consultancy | https://www.kaufmanhall.com/news/hospitals-face-2026-new-normal-rising-expenses-and-shifts-revenue-mix |
| S9 | Deutsches Ärzteblatt, Zwei von drei Krankenhäusern haben rote Zahlen geschrieben | undated in extract; data for 2024 | 2026-12-31 | extract | news | https://www.aerzteblatt.de/news/zwei-von-drei-krankenhausern-haben-rote-zahlen-geschrieben-d29a94f8-a5b8-4627-b56a-bc1182b9a4b2 |
| S10 | Deutsches Ärzteblatt, Jedes zweite Krankenhaus schrieb 2024 rote Zahlen | 2026 | 2026-12-31 | extract | news | https://www.aerzteblatt.de/news/jedes-zweite-krankenhaus-schrieb-2024-rote-zahlen-02b2530b-d179-498d-b0a3-cfec0120ae88 |
| S11 | CRISIL Ratings, press release on growth in private hospitals | 2026-02 | 2026-12-31 | extract | consultancy | https://coalitiongreenwichuat.crisil.com/content/crisilratings/en/home/newsroom/press-releases/2026/02/healthy-occupancy-rising-realisations-to-drive-14-15-percent-growth-in-private-hospitals.html |
| S12 | OECD, Health at a Glance 2025: Capital expenditure in the health sector | 2025-11 | 2026-12-31 | extract | official | https://www.oecd.org/en/publications/health-at-a-glance-2025_8f9e3f98-en/full-report/capital-expenditure-in-the-health-sector_6b33bd2b |
| S13 | Devpolicy, New and important research findings about global health financing | 2025-09-23 | 2026-12-31 | extract | academic | https://devpolicy.org/new-and-important-research-findings-about-global-health-financing-20250923/ |
| S14 | Think Global Health, The State of Global Health Funding: October 2026 | 2026-10 | 2026-12-31 | extract | academic | https://www.thinkglobalhealth.org/article/the-state-of-global-health-funding-october-2026 |
| S15 | World Bank, Government Resources and Projections for Health: Uneven Progress | 2026 (page first published 2025-11-19) | 2026-12-31 | full | official | https://www.worldbank.org/en/topic/health/publication/government-resources-projections-health-financing-report |
| S16 | ICRA, Private sector investments driving capacity growth | undated in extract; plans for financial years 2026-2030 | 2026-12-31 | extract | consultancy | https://www.icra.in/Research/ViewResearchReport/6779 |
| S17 | BioSpectrum India, Indian hospital chains plan Rs 35,000 Cr capex: CareEdge Ratings | undated in extract | 2026-12-31 | extract | news | https://www.biospectrumindia.com/public/news/16/29054/indian-hospital-chains-plan-rs-35000-cr-capex-target-40-bed-capacity-expansion-by-fy29-careedge-ratings.html |
| S18 | Fierce Healthcare, Digital health funding hit $14.2B in 2025 (Rock Health data) | 2026-01 | 2026-12-31 | extract | news | https://www.fiercehealthcare.com/digital-health/jpm26-digital-health-funding-hit-142b-2025-ai-companies-taking-lions-share-dollars |
| S19 | Rock Health, H1 2026 funding and market overview | 2026-07 | 2026-12-31 | extract | company | https://rockhealth.com/insights/h1-2026-funding-and-market-overview/ |
| S20 | WHO Regional Office for Africa, Evidence brief on health workforce | undated in extract | 2026-12-31 | extract | official | https://files.aho.afro.who.int/afahobckpcontainer/production/files/Evidence_Brief_on_Health_Wokforce-Edited_Final.pdf |
| S21 | McKinsey, Overcoming sub-Saharan Africa's health workforce paradox | undated in extract | 2026-12-31 | extract | consultancy | https://www.mckinsey.com/industries/social-sector/our-insights/overcoming-sub-saharan-africas-health-workforce-paradox |
| S22 | OECD, Health at a Glance: Europe 2026: Waiting times for elective surgery | 2026 | 2026-12-31 | extract | official | https://www.oecd.org/en/publications/health-at-a-glance-europe-2026_64707ff8-en/full-report/waiting-times-for-elective-surgery_5231b491.html |
| S23 | Institute for Government, Performance Tracker 2026: NHS | 2026-11 | 2026-12-31 | extract | academic | https://www.instituteforgovernment.org.uk/publication/performance-tracker-2026/nhs |
| S24 | University of Oxford, note on NHS staff, surgery backlogs and sickness absence | 2026 | 2026-12-31 | extract | academic | https://www.phc.ox.ac.uk/news/more-nhs-staff-surgery-backlogs-sickness-absence |
| S25 | United Nations, Sustainable Development Goals Report 2026: Goal 3 | 2026 | 2026-12-31 | full | official | https://unstats.un.org/sdgs/report/2026/goal-03/ |
| S26 | Boniol and others, The global health workforce stock and distribution in 2020 and 2030, BMJ Global Health | 2022 | 2026-12-31 | full | academic | https://pmc.ncbi.nlm.nih.gov/articles/PMC9237893/ |
| S27 | WHO, Report by the Director-General on the health workforce, EB156/15 | 2025 | 2026-12-31 | extract | official | https://apps.who.int/gb/ebwha/pdf_files/EB156/B156_15-en.pdf |
| S28 | WHO, Nursing and midwifery fact sheet | undated; data to 2023 | 2026-12-31 | full | official | https://www.who.int/news-room/fact-sheets/detail/nursing-and-midwifery |
| S29 | OECD, Health at a Glance 2025: Long-term care workers | 2025-11 | 2026-12-31 | extract | official | https://www.oecd.org/en/publications/health-at-a-glance-2025_8f9e3f98-en/full-report/long-term-care-workers_9c3bdbaf.html |
| S30 | OECD, Beyond Applause? Improving working conditions in long-term care | undated in extract | 2026-12-31 | extract | official | https://www.oecd.org/en/publications/beyond-applause-improving-working-conditions-in-long-term-care_27d33ab3-en/full-report/component-5.html |
| S31 | Asia News Network, Japan to actively recruit nursing care staff from overseas | 2024-12 | 2026-12-31 | extract | news | https://asianews.network/japan-to-actively-recruit-nursing-care-staff-from-overseas/ |
| S32 | OECD, Building quality education and care for children under three | 2025 | 2026-12-31 | extract | official | https://www.oecd.org/en/publications/building-quality-education-and-care-for-children-under-three_5d960dfd-en/full-report/aligning-resources-with-needs-across-the-early-childhood-education-and-care-system_56d50edf.html |
| S33 | OECD, Health at a Glance 2025: International migration of doctors | 2025-11 | 2026-12-31 | extract | official | https://www.oecd.org/en/publications/health-at-a-glance-2025_8f9e3f98-en/full-report/international-migration-of-doctors_17ff3227.html |
| S34 | WHO Europe, Europe's dependence on foreign-trained doctors and nurses | 2025-09-16 | 2026-12-31 | full | official | https://www.who.int/armenia/news/item/16-09-2025-europe-s-dependence-on-foreign-trained-doctors-and-nurses-has-cross-border-ripple-effects--finds-new-who-europe-report |
| S35 | Courtemanche and Garuccio, How Do Certificate-of-Need Laws Affect Hospitals? NBER Working Paper 34026 | 2025-07 | 2026-12-31 | extract | academic | https://www.nber.org/papers/w34026 |
| S36 | State of Iowa, study of the certificate of need process | 2025-12 | 2026-12-31 | extract | official | https://www.legis.iowa.gov/docs/publications/DF/1594772.pdf |
| S37 | US Food and Drug Administration, Artificial Intelligence-Enabled Medical Devices | 2026-09 | 2026-12-31 | extract | official | https://www.fda.gov/medical-devices/digital-health-center-excellence/artificial-intelligence-enabled-medical-devices |
| S38 | AuntMinnie, Radiology dominates thirty years of FDA AI device approvals | 2026 | 2026-12-31 | extract | news | https://www.auntminnie.com/imaging-informatics/artificial-intelligence/article/15830219/radiology-dominates-fdas-ai-enabled-device-list |
| S39 | Lund University research portal, full results of the MASAI trial (The Lancet) | 2026 | 2026-12-31 | extract | academic | https://lup.lub.lu.se/record/7851a699-d9c4-4263-93dc-b29779d5b8d4 |
| S40 | Pragmatic randomised trial of ambient artificial intelligence and practitioner well-being (NEJM AI, PMC12858090) | 2025-11-26 | 2026-12-31 | full | academic | https://pmc.ncbi.nlm.nih.gov/articles/PMC12858090 |
| S41 | Ambient AI Scribes in Clinical Practice: A Randomized Trial (PubMed) | undated in extract | 2026-12-31 | extract | academic | https://pubmed.ncbi.nlm.nih.gov/41497288/ |
| S42 | Journal article on certificate of need laws (Sage, 10.1177/00469580241251937) | 2024 | 2026-12-31 | extract | academic | https://journals.sagepub.com/doi/10.1177/00469580241251937 |

## 9. Challenge

| Claim ID | Problem | Severity | Evidence | Answer and change made |
|---|---|---|---|---|
