"""The second brain's content. Nothing here may be invented: build.py checks that every quote is
on one line of the named report, and that every web address appears in the reports.

N(id, kind, title, evidence, note, why, [(file, quote)...], [part of a web address...])
L(from, to, reason, file, quote, guess=False)
Evidence: S strong, M medium, W weak, G guess or untested, X points against, T topic (not graded)
"""
F = {
    "FIN": "research2/FINAL.md", "ATK": "research2/final/ATTACK.md", "OUT": "research2/final/recheck_output.txt",
    "RES": "research/REPORT.md", "MON": "research2/money/REPORT.md", "SKL": "research2/skills/REPORT.md",
    "TRD": "research2/trends/REPORT.md", "M6": "research2/money/batches/06-markets.md",
    "M7A": "research2/money/batches/07a-grid-storage.md", "M7C": "research2/money/batches/07c-photonics-chips.md",
    "M8": "research2/money/batches/08-source-check.md", "S1": "research2/skills/batches/01-scarce-skills.md",
    "S2": "research2/skills/batches/02-how-they-learned.md", "S3": "research2/skills/batches/03-contests.md",
    "S4": "research2/skills/batches/04-other-proof.md", "S5": "research2/skills/batches/05-content-demand.md",
    "LIV": "research2/skills/tests/LIVE-CHECKS.md", "R8": "research/batches/08-proof-of-skill.md",
    "SIG": "research/signal-tests/RESULTS.md", "R5": "research/batches/05-disclosures.md",
}
NODES, LINKS = [], []


def N(id, kind, title, ev, note, why, refs, urls=()):
    NODES.append(dict(id=id, kind=kind, title=title, ev=ev, note=note, why=why, refs=list(refs), urls=list(urls)))


def L(a, b, why, file, quote, guess=False):
    LINKS.append(dict(a=a, b=b, why=why, file=file, quote=quote, guess=guess))


# ---------------------------------------------------------------- bets
N("bet-chips", "bet", "Bet 1: Open chips, really made", "M",
  "Design a small chip, test it hard, have it made, and publish everything. First choice in the final report. A chip that runs cannot be faked. It is slow and partly paid: one small design with its board is €395. It fails if AI-written tests find as many planted bugs as yours, or if no maintainer accepts your work in six months.",
  "Graded for this map, not by a report. The main figures were opened at the source, but the survey is by a tool seller and proves no shortage of people.",
  [("FIN", "1. **Open chips, designed, tested and really made**"), ("FIN", "AI-written tests find as many planted bugs as yours do"), ("FIN", "one small design with its board is €395")],
  ["tinytapeout.com/chips/", "app.tinytapeout.com/calculator"])
N("bet-power", "bet", "Bet 2: Power electronics, measured", "M",
  "Build converters, predict the losses first, then measure and publish the gap. Second choice. AI cannot do the measuring for you. It fails if no engineer uses or corrects your data, or if the grid feature is a cheap software setting. Stay at 24 V or below until supervised.",
  "Graded for this map, not by a report. Demand signs were opened at the source, but there is no neutral proof of a skill shortage and few examples of one person becoming known this way.",
  [("FIN", "2. **Power electronics, built and measured in public**"), ("FIN", "I found no neutral proof of a skill shortage"), ("FIN", "stay at 24 V or below until supervised")],
  ["ercot.com/mktrules/issues/NOGRR272"])
N("bet-fastai", "bet", "Bet 3: Faster AI on real hardware", "M",
  "Make AI models run faster and cheaper, and publish measured results. It has the best breakout stories, but only winners were counted. It is the most crowded bet and the fastest to be automated, and records need rented GPUs.",
  "Graded for this map, not by a report. Good sources for the speed records and AI limits; the success stories are search summaries about winners only.",
  [("FIN", "3. **Making AI faster and cheaper on real hardware**"), ("FIN", "The most crowded bet, the fastest to be automated")],
  ["arxiv.org/abs/2607.14541", "metr.org/notes/2026-04-21"])
N("bet-motors", "bet", "Bet 4: Robot motors, compared", "W",
  "Build a public test rig and compare robot motors in the open. Methods for testing exist, but no open set comparing many designs was found. Parts and a rig cost more than the other bets, and robot hype may cool.",
  "The final report calls this evidence the thinnest of the five.",
  [("FIN", "4. **Robot motors and joints, compared in the open**"), ("FIN", "**Evidence.** The thinnest.")])
N("bet-specs", "bet", "Bet 5: Right specifications", "W",
  "AI now proves code cheaply, so the hard part moves to saying what to prove. This bet is last because AI is close to doing that too: in one study it wrote arguably valid specifications for up to 98.8% of small problems.",
  "The report says this bet is close to being disproved.",
  [("FIN", "5. **Writing the right specifications for machine-checked code and chips**"), ("FIN", "arguably valid ones for up to 98.8% of the small problems")],
  ["arxiv.org/abs/2605.23772", "arxiv.org/abs/2610.03994"])

# ---------------------------------------------------------------- fields: markets
MK = "Graded from the market table: committed money seen from two kinds of payer, mostly in search summaries."
ONE = "Strong money, but all from one kind of payer, so the report keeps it apart."
N("f-chips", "field", "Chip packaging and chip equipment", "M", "Machines and methods for building and testing chips. Investors and chip makers are both paying. It leans heavily on AI building, and would suffer if cloud firms cut spending.", MK,
  [("MON", "| Chip packaging and chip equipment | Investors, chip makers | High |"), ("M6", "| Advanced packaging and chip equipment |")])
N("f-photonics", "field", "Photonics and optical links", "M", "Moving data with light instead of wires. Investors and makers are paying. 51% of its venture money is linked to AI.", MK,
  [("MON", "| Photonics and optical links | Investors, makers | High |"), ("M6", "51% of its venture money is AI-linked")])
N("f-boards", "field", "Circuit boards", "M", "Booming, but the boom does not reach pay: none of six employers checked clears the report's pay line.", MK,
  [("MON", "| Circuit boards | Makers, customers | High |"), ("MON", "Circuit boards are booming, and none of six employers checked clears the pay line")])
N("f-defence", "field", "Defence electronics and drones", "M", "US contracts for missiles and radar rose sharply, but ammunition fell. Most of the money goes to old giants, not small firms, and many of the jobs need US-person status.",
  "Contract figures were opened and reproduced; the rest is mostly search summaries.",
  [("MON", "| Defence electronics, munitions, drones | Governments, investors | Low |"), ("ATK", "**The money goes to old giants.**")])
N("f-space", "field", "Space launch and satellites", "M", "Investors and customers are paying, but orders rest mainly on one firm, Rocket Lab.", MK,
  [("MON", "| Space launch and satellites | Investors, customers | Part |"), ("M6", "Orders rest mainly on Rocket Lab")])
N("f-storage", "field", "Energy storage", "M", "Batteries and heat stores for the grid. Venture money grew 93%, but only about 10% without three big deals. Cheaper Chinese cells and tariffs are the main risks.", MK,
  [("MON", "| Energy storage | Investors, battery buyers | Part |"), ("M6", "Venture growth is +93%, but about +10% without three deals")])
N("f-turbines", "field", "Gas turbines", "M", "Makers and power buyers are paying. A crack already shows: SoftBank gave up turbine reservations and took a $3.7bn charge in November.", MK,
  [("MON", "| Gas turbines | Makers, power buyers | Part |"), ("MON", "SoftBank gave up gas turbine reservations and took a $3.7bn charge in November")])
N("f-engines", "field", "Aircraft engines and repair", "M", "Makers and airlines are paying. It stands mostly alone, apart from AI spending. The repair work itself mostly misses the report's pay line.", MK,
  [("MON", "| Aircraft engines and repair | Makers, airlines | Low |"), ("M6", "Aircraft engines stand mostly alone")])
N("f-grid", "field", "Power grid", "M", "29 US utilities raised spending 16% in nine months. All of this money comes from one kind of payer, the utilities. It would stop if regulators refused price rises.", ONE,
  [("MON", "power grid | Utilities | Part | Regulators refuse price rises"), ("M6", "29 regulated US utilities raised spending 16%")])
N("f-ships", "field", "Shipbuilding and sea drones", "M", "US shipbuilding contracts rose 33% in a year. Governments are the only payer, and budgets or late ships could stop it.", ONE,
  [("MON", "shipbuilding and sea drones | Governments | Low"), ("M6", "US shipbuilding contracts +33%")])
N("f-dctrades", "field", "Data-centre trades", "M", "Power and cooling work for data centres. Five cloud firms about doubled their spending. If they cut, this falls with them.", ONE,
  [("MON", "data-centre trades | Data-centre owners | High"), ("M6", "Five cloud firms about doubled spending")])
N("f-ai", "field", "AI building boom", "M", "The force under much of this map. AI spending drives chips, power equipment, share prices and venture money. Many things that look separate are really one bet on it.",
  "Several reports reach this, with company figures mostly read as search summaries.",
  [("RES", "**AI spending is holding up a lot of other things.**"), ("MON", "**Much of it is one bet.**"), ("RES", "Amazon, Alphabet, Microsoft and Meta spent about $207bn in one quarter")])
for m in ["f-chips", "f-photonics", "f-boards"]:
    row = {"f-chips": "| Chip packaging and chip equipment | Investors, chip makers | High |", "f-photonics": "| Photonics and optical links | Investors, makers | High |", "f-boards": "| Circuit boards | Makers, customers | High |"}[m]
    L(m, "f-ai", "Leans on AI spending: high", "MON", row)
L("f-dctrades", "f-ai", "Leans on AI spending: high", "MON", "data-centre trades | Data-centre owners | High")
L("f-space", "f-ai", "Leans on AI spending: in part", "MON", "| Space launch and satellites | Investors, customers | Part |")
L("f-storage", "f-ai", "Leans on AI spending: in part", "MON", "| Energy storage | Investors, battery buyers | Part |")
L("f-turbines", "f-ai", "Leans on AI spending: in part", "MON", "| Gas turbines | Makers, power buyers | Part |")
L("f-grid", "f-ai", "Leans on AI spending: in part", "MON", "power grid | Utilities | Part |")
for b in ["bet-chips", "bet-fastai", "bet-specs"]:
    L(b, "f-ai", "Partly rises and falls with AI spending", "FIN", "Bets 1, 3 and 5 partly rise and fall together with AI spending")
L("bet-power", "f-grid", "Demand comes from grids as well as AI", "FIN", "demand comes from grids as well as AI")

# topics
TP = "A topic that groups other notes. It makes no claim, so it has no grade."
N("f-economy", "field", "World economy", "T", "Two forces drove 2026: AI building, and a war that shut most oil traffic through the Strait of Hormuz. Growth held up, prices rose, and most central banks went from cutting rates to raising them.", TP,
  [("RES", "**Two forces drove 2026: AI building, and a war that shut most of the oil traffic")])
N("f-forecast", "field", "What predicts anything", "T", "The first report tested 27 signals. Most popular ones do not predict much. One clearly holds up: countries that grew fast tend to keep growing faster.", TP,
  [("RES", "**Most popular signals do not predict much.**")])
N("f-learning", "field", "How to learn", "T", "What experiments say about studying, and how top people learned. The best evidence on how to study comes from experiments, not from famous people.", TP,
  [("S2", "**The best evidence for how to study does not come from famous people.**")])
N("f-proof", "field", "Getting noticed", "T", "Which public work makes employers or universities pay attention. No study found shows that a contest result, a chip or a forecasting record leads to a job.", TP,
  [("RES", "**Nobody has shown that a contest place, a chip or a forecasting record leads to a job.**")])
N("f-video", "field", "Engineering videos", "T", "No video topic is proven to have unmet demand. Advanced engineering topics have real but small audiences, and small channels earn little from adverts.", TP,
  [("SKL", "**No video topic is proven to have unmet demand.**")])
L("f-economy", "f-ai", "AI building was one of two forces behind 2026", "RES", "**Two forces drove 2026: AI building")

# ---------------------------------------------------------------- skills
TWO = "Two of three signs of real scarcity, but both rest on broad groups, not this one job."
ONES = "One of three signs of scarcity. Plausible, not proven."
NOT = "Not tested: no neutral data was found, mostly recruiters' claims. That is not the same as false."
AG = "Evidence against a shortage, or mixed."


def skill(id, title, ev, note, why, quote, urls=(), extra=()):
    N(id, "skill", title, ev, note, why, [("S1", quote), *extra], urls)


skill("s-power-systems", "Power-system engineering", "M", "Keeping the grid safe, including the relays that cut off faults. Germany had 238 open energy and electrical jobs per 100 unemployed engineers in Q3 2026, down from 271. Grid protection on its own was not tested.", TWO, "238 open jobs per 100 unemployed in Q3 2026, down from 271", ["idw-online.de/de/news879664", "vde.com/de/presse"])
skill("s-nuclear", "Nuclear work", "M", "US nuclear utility pay rose 2.7% after inflation in 2025, against 1.5% nationally. Mostly closed without US citizenship.", TWO, "US nuclear utility pay rose 2.7% after inflation in 2025", ["energy.gov/ne/articles"], [("SKL", "**Mostly closed without citizenship:** US nuclear, defence")])
skill("s-dc-electrical", "Data-centre electrical work", "M", "Sites reportedly pay about 32% more than other building work. It takes a 4-5 year apprenticeship and a state licence.", TWO, "Data-centre sites pay about 32% more than other building work", ["insurancejournal.com/news/national/2026/07/08"])
skill("s-civil", "Civil engineering", "W", "The highest ratio of any German engineering group: 318 open jobs per 100 unemployed. Added late, and not one of the 29 skills tested in full.", ONES, "318 open jobs per 100 unemployed in Q3 2026", ["idw-online.de/de/news879664"])
skill("s-line", "Power line work", "W", "Training takes 3.5-4 years, and retirements outpace new trainees in the US. Pay evidence is mixed.", ONES, "Training takes 3.5-4 years, and retirements outpace new trainees", ["apprenticeship.gov"])
skill("s-mining", "Mining engineering", "W", "14 US programmes graduated 162 students in 2023, against 400-600 wanted a year. Other counts run to 300.", ONES, "14 US programmes graduated 162 students in 2023", ["nationalacademies.org/read/27733"])
skill("s-chip-design", "Chip design", "W", "In Taiwan, median pay for digital design rose 22% in a year, by one job board's count. The report calls its own point here generous. Usually needs a master's degree.", ONES, "digital design median pay up 22% in a year", ["blog.104.com.tw/?p=230311"])
skill("s-verif", "Chip verification", "X", "Proving a chip design works before it is made. The author of the main industry study says the data do not support a simple shortage story. Learn it because bet 1 needs it, not because it is scarce.", AG, "do *not* support a simple", ["blogs.sw.siemens.com/verificationhorizons/2026/09/08"], [("SKL", "Do not pick these *because of* a shortage story")])
skill("s-power-elec", "Power electronics", "G", "Converters and inverters. Shortage claims come from trade shows and makers, with no neutral source. Usually needs a degree.", NOT, "Trade-show and maker claims", ["mgrid.org/2026/02/28"])
skill("s-gpu", "GPU and compiler work", "G", "Making chips run code fast. 'Scarcest talent in AI' comes from a recruiting company. AI agents are already strong at parts of it.", NOT, "**GPU kernel and compiler performance**", ["herohunt.ai"], [("FIN", "such as writing proofs and tuning GPU code")])
skill("s-ml", "Machine learning", "W", "AI skills carried a 23% pay premium in 11 million UK adverts up to mid-2024. A pay site reportedly says the premium has stopped growing, on a tiny sample.", ONES, "AI skills carried a 23% advert-pay premium", ["arxiv.org/abs/2312.11942"])
skill("s-automation", "Automation and controls", "W", "Controls posts took 72 days to fill in 2025, against 54-56 days for other jobs. The two figures come from different sources.", ONES, "72 days to fill controls posts in 2025", ["supplychain247.com"])
skill("s-pentest", "Penetration testing", "X", "Breaking into systems to test them. US adverts fell 45.9% in January-September 2026.", AG, "US penetration-tester adverts fell 45.9%", ["infosecurity-magazine.com/news/cybersecurity-job-postings-fall"])
skill("s-gnc", "Rocket and aircraft guidance", "G", "Steering rockets and aircraft. The '20-40% more pay' claim comes from a jobs blog with no method. US export rules and clearance apply.", NOT, "comes from a jobs blog with no method", ["zerogtalent.com"])
skill("s-trading", "Trading research", "W", "Pays very well, but seats are scarce, not people: about 115,900 applicants for 350 internships at one firm.", ONES, "about 115,900 applicants for 350 internships", ["fortune.com/2026/06/11"])
skill("s-ics", "Industrial control security", "G", "Protecting factory and plant systems. Surveys show more attacks, but no pay or hiring data was found, and the survey firm sells training.", NOT, "**Security of industrial control systems**", ["sans.org/white-papers"])
skill("s-shipyard", "Shipyard trades", "W", "One US yard lost 50-60% of its first-year staff. Partly a pay problem. Needs US citizenship.", ONES, "One yard lost 50-60% of first-year staff", ["news.usni.org/2025/03/11"])
skill("s-aircraft-mx", "Aircraft maintenance", "W", "American Airlines mechanics got 12-15% at once, then 3% a year. That is one contract. Needs a mechanic licence.", ONES, "American Airlines mechanics got 12-15% at once", ["dallasnews.com"])
skill("s-atc", "Air traffic control", "W", "2% of applicants succeed, and certified staff are below target. Needs US citizenship and has an age limit.", ONES, "2% of applicants succeed", ["gao.gov/blog"])
skill("s-shipofficers", "Ship officers", "W", "Senior officer pay rose 5-8%. Ordinary crew are in surplus.", ONES, "Senior officer pay up 5-8% on 2025", ["bimco.org/news-insights"])
skill("s-medphys", "Medical physics", "W", "Checking radiation treatment. 164 new US certificates in 2024, against an estimated 180-270 retirements. Pay fell behind prices.", ONES, "164 new US certificates in 2024", ["doi.org/10.1002/acm2.70938"])
skill("s-geriatric", "Geriatric medicine", "W", "About 70% of US training places were filled in 2022-23. It pays about $20,000 less than general internal medicine.", ONES, "About 70% of US training places filled in 2022-23", ["healthjournalism.org"])
skill("s-anaesthesia", "Anaesthesia doctors", "W", "A US projection has supply falling from 95% of need in 2025 to 86% in 2037. Nurse anaesthetists head for a surplus.", ONES, "supply falls from 95% of need in 2025 to 86% in 2037", ["doi.org/10.1213/ANE.0000000000008328"])
skill("s-actuary", "Actuarial work", "W", "Pricing insurance risk. Attempts at the first two US exams roughly halved in a decade. No pay growth was found.", ONES, "Attempts at the first two US exams roughly halved in a decade", ["oliverwyman.com"])
skill("s-explosives", "Explosives and propellants", "G", "Policy papers call the workforce 'greying', but none gave a count. Needs citizenship and clearance.", NOT, "**Explosives and propellant engineering**", ["dsm.forecastinternational.com"])
skill("s-turbine-service", "Gas-turbine field service", "G", "One newsletter says 37% of firms find hiring very hard, with no primary source.", NOT, "**Gas-turbine field service**", ["antonios-newsletter"])
skill("s-winding", "Large-transformer winding", "G", "One California advert offered $17 an hour, which is not what a fierce shortage looks like. It is only one advert.", NOT, "**Large-transformer winding**", ["itiger.com/news"])
skill("s-fab-tech", "Chip-plant technicians", "G", "Forecast gaps of 67,000 to 157,000 come from industry bodies and consultants. Forecasts are not open jobs.", NOT, "**Chip-plant technicians and equipment service**", ["semiconductors.org/chipping-away"])
skill("s-regulatory", "Regulatory affairs", "X", "Getting drugs and devices approved. The '12% more pay with our certificate' figure comes from the body that sells the certificate.", AG, "**Regulatory affairs**", ["raps.org"])
skill("s-biologics", "Biologic drug making", "X", "Massachusetts added only 238 such jobs after two years of falls.", AG, "Massachusetts added only 238 such jobs", ["wbur.org"])
BS = "Named as what the bet needs. Nobody tested whether it is scarce."
N("s-verilog", "skill", "Verilog and cocotb testing", "G", "The language for describing chips, and a free way to test them in Python. Learn by breaking a small open chip and writing the test that catches it.", BS, [("FIN", "Verilog, then testing with cocotb, then formal checks with SymbiYosys")])
N("s-formal", "skill", "Formal proof and Lean", "G", "Using maths to prove code or chips correct. Lean is the language; SymbiYosys does it for chips. Start with the free Lean books. Proving itself is getting cheap.", BS, [("FIN", "Logic, the Lean language, chip assertions"), ("ATK", "agents proved all 1,325 theorems")], ["arxiv.org/abs/2610.03994"])
N("s-measure", "skill", "Careful measurement", "G", "Predict on paper, build, measure, explain the gap. The money report found that heat, vibration, radio and electronics jobs all ask for test results, not only design.", "Seen in a small, uneven sample of adverts. Not tested for scarcity.", [("FIN", "Predict on paper, build, measure, explain the gap"), ("MON", "**Building a thing and measuring it.**")])
N("s-motor", "skill", "Motor control and test rigs", "G", "Motor control, mechanics and heat. Start with SimpleFOC and one cheap motor. Bet 2 teaches half of it.", BS, [("FIN", "Start with SimpleFOC and one cheap motor; bet 2 teaches half of it")])
N("s-lowlevel", "skill", "Python, C++ and how chips work", "G", "What bet 3 needs. Reproduce one record, change one thing, and publish failures too.", BS, [("FIN", "Python, C++, computer architecture, experiment design")])
ST = "Supported by many experiments, though mostly on classroom learning."
N("s-selftest", "skill", "Test yourself", "S", "Testing yourself beats rereading: a medium gain across 222 classroom studies with 48,478 students.", ST, [("S2", "| Test yourself instead of rereading |")], ["doi.org/10.1037/bul0000309"])
N("s-spacing", "skill", "Spread practice out", "S", "Study in separate sessions instead of one long one. Supported by 317 experiments, mostly on memory for words.", ST, [("S2", "| Spread practice out |")], ["doi.org/10.1037/0033-2909.132.3.354"])
N("s-examples", "skill", "Solved examples first", "M", "Study worked examples, then solve alone. A clear gain in maths. Better supported for beginners than learning only by building.", "One pooled study, seen in a search summary.", [("S2", "| Study solved examples first |"), ("S2", "Solved examples first, then unaided problems, has better support for beginners")], ["doi.org/10.1007/s10648-023-09745-1"])
N("s-feedback", "skill", "Scored feedback", "M", "Get scored by someone else, often. Under an hour of training with scores improved forecasting accuracy 6-11%.", "One study of forecasting, read as an abstract.", [("S2", "| Short training with scored feedback |"), ("SKL", "Get scored by someone else, often")], ["doi.org/10.1017/S1930297500004599"])
N("s-aihints", "skill", "AI for hints, not answers", "M", "Students with a plain chatbot scored 17% lower once it was taken away. A version that gave hints did no harm, but no measurable good either.", "One strong trial; other studies are mixed.", [("S2", "students with a plain chatbot scored 17% lower once it was removed")], ["doi.org/10.1073/pnas.2422633122"])
for s, q in [("s-selftest", "| Test yourself instead of rereading |"), ("s-spacing", "| Spread practice out |"), ("s-examples", "| Study solved examples first |"), ("s-feedback", "| Short training with scored feedback |"), ("s-aihints", "**AI help is mixed, and how it is used matters.**")]:
    L(s, "f-learning", "One of the study methods with evidence", "S2", q)
L("bet-chips", "s-verilog", "First skill to learn", "FIN", "Verilog, then testing with cocotb, then formal checks with SymbiYosys")
L("bet-chips", "s-formal", "Third step: formal checks", "FIN", "Verilog, then testing with cocotb, then formal checks with SymbiYosys")
L("bet-chips", "s-verif", "The bet is about chips that are tested as well as designed", "FIN", "### 1. Open chips, designed, tested and really made")
L("bet-chips", "s-chip-design", "The bet is about designing chips", "FIN", "### 1. Open chips, designed, tested and really made")
L("bet-power", "s-power-elec", "The skill this bet builds", "FIN", "### 2. Power electronics, built and measured in public")
L("bet-power", "s-measure", "One of the skills to learn", "FIN", "Converter design, magnetics, control, careful measurement")
L("bet-fastai", "s-lowlevel", "Skills to learn", "FIN", "Python, C++, computer architecture, experiment design")
L("bet-fastai", "s-gpu", "Tuning GPU code is the part AI is taking over", "FIN", "such as writing proofs and tuning GPU code")
L("bet-motors", "s-motor", "Skills to learn", "FIN", "Motor control, mechanics, heat, test rigs")
L("bet-power", "s-motor", "Bet 2 teaches half of this skill", "FIN", "bet 2 teaches half of it")
L("bet-specs", "s-formal", "Skills to learn", "FIN", "Logic, the Lean language, chip assertions")
L("bet-specs", "bet-chips", "Specify things you built in bet 1", "FIN", "then specify things you built in bet 1")
for s, f, q in [("s-power-systems", "f-grid", "### Energy, grid and materials"), ("s-line", "f-grid", "### Energy, grid and materials"), ("s-winding", "f-grid", "### Energy, grid and materials"), ("s-nuclear", "f-energy", "### Energy, grid and materials"), ("s-mining", "f-energy", "### Energy, grid and materials"), ("s-civil", "f-energy", "### Energy, grid and materials")]:
    L(s, f, "Listed under energy, grid and materials", "S1", q)
L("s-dc-electrical", "f-dctrades", "The same trade", "S1", "Data-centre sites pay about 32% more than other building work")
L("s-turbine-service", "f-turbines", "Work on the same machines", "S1", "**Gas-turbine field service**")
L("s-fab-tech", "f-chips", "Work on chip equipment", "S1", "**Chip-plant technicians and equipment service**")
for s in ["s-gnc", "s-explosives"]:
    L(s, "f-defence", "Listed under defence, aerospace and sea", "S1", "### Defence, aerospace and sea")
L("s-shipyard", "f-ships", "Work in the same yards", "S1", "**Submarine welding and shipyard trades**")
L("s-aircraft-mx", "f-engines", "Keeping aircraft flying", "S1", "**Aircraft maintenance**")
for s in ["s-atc", "s-shipofficers"]:
    L(s, "f-spacerobots", "Listed under defence, aerospace and sea", "S1", "### Defence, aerospace and sea")
for s in ["s-medphys", "s-geriatric", "s-anaesthesia", "s-regulatory", "s-biologics"]:
    L(s, "f-health", "Listed under health, biotech and insurance", "S1", "### Health, biotech and insurance")
L("s-actuary", "f-money", "Pricing insurance risk", "S1", "**Actuarial work** (pricing insurance risk)")
for s in ["s-ml", "s-gpu", "s-pentest", "s-ics"]:
    L(s, "f-computing", "Listed under chips, software, AI and trading", "S1", "### Chips, software, AI and trading")
L("s-automation", "f-computing", "Listed under chips, software, AI and trading", "S1", "### Chips, software, AI and trading")

# ---------------------------------------------------------------- companies from the money report's tables (rows are parsed by build.py)
COMPANY_FIELD = {"Hon. Precision": "f-chips", "Global Unichip": "f-chips", "eMemory": "f-chips", "Lasertec": "f-chips", "HPSP": "f-chips", "Leeno Industrial": "f-chips",
                 "Sanki Engineering": "f-dctrades", "Daidan": "f-dctrades", "Asahi Kogyosha": None, "HD Hyundai Electric": "f-grid", "SMBC Aviation Capital": "f-engines", "BOC Aviation": "f-engines", "NERC": "f-grid",
                 "Muon Space": "f-space", "CHAOS Industries": "f-defence", "Neros": "f-defence", "True Anomaly": "f-space", "Vannevar Labs": "f-defence", "Peak Energy": "f-storage", "Gridmatic": "f-grid",
                 "Ayar Labs": "f-photonics", "nEye": "f-photonics", "Amperesand": "f-grid", "Heron Power": "f-grid", "California ISO": "f-grid", "ERCOT": "f-grid", "Form Energy": "f-storage", "Antora Energy": "f-storage",
                 "Arbor Energy": "f-turbines", "Beehive Industries": "f-engines", "Saronic": "f-ships", "Astranis": "f-space", "K2 Space": "f-space", "Stoke Space": "f-space", "Hubble Network": "f-space", "Northwood Space": "f-space",
                 "Stream Data Centers": "f-dctrades", "Fluidstack": "f-dctrades", "Sprig Electric": "f-dctrades"}
COMPANY_FIELD["Sanki Engineering"] = None  # building services; the report does not tie it to data centres
COMPANY_URL = {"Hon. Precision": ["udn.com/news/story/7240/9598305"], "Global Unichip": ["money.udn.com/money/amp/story/5607/9598746"], "eMemory": ["money.udn.com/money/amp/story/5607/9598748"], "Lasertec": ["edinetdb.jp/company/E01991"],
               "HPSP": ["etfshopping.com/stock/403870"], "Leeno Industrial": ["etfshopping.com/stock/058470"], "Sanki Engineering": ["the-shashi.com/tse/1961"], "Daidan": ["edinetdb.jp/company/E00194"], "Asahi Kogyosha": ["salesnow.jp"],
               "HD Hyundai Electric": ["ceoscoredaily.com"], "SMBC Aviation Capital": ["smbc.aero/sites"], "BOC Aviation": ["bocaviation.com"], "NERC": ["nerc.com/globalassets"], "Peak Energy": ["pv-magazine-usa.com/2026/10/23"],
               "Amperesand": ["businesswire.com/news/home/20251118244299"], "Heron Power": ["techcrunch.com/2026/02/18/heron-power"], "Form Energy": ["energy-storage.news/iron-air"], "Beehive Industries": ["businesswire.com/news/home/20260409529770"],
               "Arbor Energy": ["businesswire.com/news/home/20251021233233"], "Astranis": ["satellitetoday.com/finance/2026/05/06"], "True Anomaly": ["businesswire.com/news/home/20260428626943"], "Northwood Space": ["techcrunch.com/2026/01/27/northwood"],
               "Stoke Space": ["techcrunch.com/2026/09/08/stoke"], "Hubble Network": ["satnews.com/2026/09/24"], "Neros": ["therobotreport.com/neros"], "nEye": ["businesswire.com/news/home/20260414407496"]}
COMPANY_EXTRA = {
    "Amperesand": "Ten of its openings are in Singapore, including a power-control intern and a firmware intern, with no US-person wording.",
    "Muon Space": "All 105 live adverts use US-person, US-citizen or ITAR wording.",
    "True Anomaly": "All 189 live adverts use US-person, US-citizen or ITAR wording.",
    "K2 Space": "All 251 live adverts use US-person, US-citizen or ITAR wording.",
    "Astranis": "All 143 live adverts use US-person, US-citizen or ITAR wording.",
    "Hubble Network": "All 17 live adverts use US-person, US-citizen or ITAR wording.",
    "Stoke Space": "All 79 live adverts use US-person, US-citizen or ITAR wording.",
    "CHAOS Industries": "Of 178 live adverts, 62 use US-person wording and 117 mention a clearance.",
    "Vannevar Labs": "Of 33 live adverts, 29 mention a clearance.",
    "Neros": "14 of 104 live adverts use US-person wording.",
    "Peak Energy": "None of its 28 live adverts uses US-person wording.",
    "Antora Energy": "None of its 40 live adverts uses US-person wording.",
    "Gridmatic": "None of its 10 live adverts uses US-person wording.",
}
US_BOARD = {"Muon Space": "  muonspace ", "True Anomaly": "  trueanomalyinc ", "K2 Space": "  k2spacecorporation ", "Astranis": "  astranis ", "Hubble Network": "  hubblenetwork ", "Stoke Space": "  stokespacetechnologies ",
            "CHAOS Industries": "  chaosindustries ", "Vannevar Labs": "  vannevarlabs ", "Neros": "  nerostechnologies ", "Peak Energy": "  peakenergy ", "Antora Energy": "  antora ", "Gridmatic": "  gridmaticinc "}


def co(id, title, ev, note, why, refs, urls=()):
    N(id, "company", title, ev, note, why, refs, urls)


LIVE = "Openings were counted on the live job board."
SS = "Seen only in search summaries."
co("c-tenstorrent", "Tenstorrent", "S", "Chip company with open code. About 93 of 140 openings were outside the US: Toronto, Belgrade, Tokyo, Bengaluru and others, including verification. No US-person wording.", LIVE, [("FIN", "Tenstorrent (about 93 of 140 openings outside the US)"), ("ATK", "Tenstorrent, about 93 of 140")])
co("c-lightmatter", "Lightmatter", "M", "Chips that move data with light. 14 openings outside the US, mostly Toronto. It has a softer export-control line. The report found no funding, sales or order since July 2025.", "Openings were counted live, but the firm's finances are unclear.", [("ATK", "Lightmatter, 14, mostly Toronto"), ("M8", "No funding, sales or order found since July 2025")])
co("c-lowrisc", "lowRISC", "W", "Open chip group in Cambridge, UK. It says it sponsors visas.", SS, [("FIN", "lowRISC in Cambridge, which says it sponsors visas [S]")])
co("c-axelera", "Axelera AI", "W", "Dutch maker of low-power AI chips. Raised $250m in February 2026.", SS, [("FIN", "Axelera AI, Netherlands [S]"), ("research2/money/batches/01-venture.md", "| Netherlands | $250m, 24 Feb 2026 | Low-power AI chips")])
co("c-submer", "Submer", "W", "Named in the final report as a company for bet 2. None of its 7 live adverts uses US-person wording.", "The job board was counted live; little else was checked.", [("FIN", "Heron Power, Antora, Peak Energy, Submer"), ("OUT", "  submer ")])
co("c-inferact", "Inferact (vLLM)", "W", "Company built on vLLM, free software that serves AI models fast. The vLLM team raised $150m.", SS, [("FIN", "the vLLM team raised $150m [S]")])
co("c-normal", "Normal Computing", "W", "Named in the final report for bet 5, as a chip company with a London role. The reports say little else about it.", SS, [("FIN", "Normal Computing (chips), Harmonic and Logical Intelligence, all with London roles")])
co("c-harmonic", "Harmonic", "W", "Named in the final report for bet 5, with a London role. The reports say little else about it.", SS, [("FIN", "Normal Computing (chips), Harmonic and Logical Intelligence, all with London roles")])
co("c-logical", "Logical Intelligence", "W", "Named in the final report for bet 5, with a London role. The reports say little else about it.", SS, [("FIN", "Normal Computing (chips), Harmonic and Logical Intelligence, all with London roles")])
co("c-leanfro", "Lean FRO", "W", "Named in the final report for bet 5, with remote roles. The reports say little else about it.", SS, [("FIN", "the Lean FRO, remote [S]")])
co("c-mjbots", "mjbots", "W", "Makes open motor controllers. The report has no checked list of companies for bet 4 and says so.", SS, [("FIN", "mjbots (open motor controllers) [S]. I have no checked list; that is a gap.")])
co("c-janestreet", "Jane Street", "M", "Trading firm that also runs puzzles and chip contests. Paid about $2.68m a head in 2025. No first-hand case of a puzzle solver being hired was found.", "Pay is a reported company figure; the hiring claim has no case behind it.", [("RES", "Jane Street about $2.68m a head in 2025"), ("S3", "I found **no** first-hand case of a puzzle solver being hired")], ["blog.janestreet.com/protocol-emulator"])
co("c-imc", "IMC", "M", "Trading firm behind the Prosperity contest. One winner got an interview, passed it and became an intern.", "A named case, but told by the employer itself.", [("S3", "| **IMC Prosperity** (enrolled students, 18+) |"), ("S3", "Source is the employer's own marketing")], ["imc.com/us/corporate-news/prosperity-4"])
co("c-zed", "Zed", "M", "Makes a code editor. It has published two articles about staff hired through their GitHub contributions.", "Named cases told by the employer, seen in search summaries.", [("S4", "has published two articles on staff")], ["zed.dev/blog/hired-through-github-part-1"])
co("c-h2o", "H2O.ai", "M", "AI firm that hired several Kaggle experts. One was later banned for cheating and lost that job.", "Named cases, but old.", [("S3", "| **H2O.ai** hired Marios Michailidis"), ("SKL", "| Kaggle experts were hired by H2O.ai |")])
co("c-nvidia", "Nvidia", "M", "Makes AI chips. Employs 15 of 387 Kaggle grandmasters counted in one paper.", "Counted in one paper that was read in full.", [("S3", "Nvidia employs 15, Rist 9 and H2O 7")], ["arxiv.org/abs/2604.08001"])
co("c-openai", "OpenAI", "W", "AI lab. Two people here joined it after well-known public projects.", SS, [("S4", "Peter Steinberger joined OpenAI after OpenClaw"), ("S4", "joined OpenAI that December")])
co("c-hf", "Hugging Face", "W", "Hosts open AI models. Georgi Gerganov's llama.cpp team joined it in February 2026.", SS, [("S4", "llama.cpp team joined Hugging Face")], ["simonwillison.net/2026/Feb/20"])
co("c-fab2", "Fab2 (was Atomic Semi)", "W", "Compact chip factories. Co-founded by Sam Zeloof and chip designer Jim Keller in 2022; later raised $500m.", SS, [("S4", "later raised $500m as Fab2")], ["citybiz.co/article/906156"])
for c, q in [("c-tenstorrent", "Tenstorrent (about 93 of 140 openings outside the US)"), ("c-lightmatter", "Lightmatter in Toronto [O]"), ("c-lowrisc", "lowRISC in Cambridge"), ("c-axelera", "Axelera AI, Netherlands [S]")]:
    L("bet-chips", c, "Company to watch for bet 1", "FIN", q)
for c, q in [("c-amperesand", "Amperesand, with power-control and firmware intern adverts in Singapore"), ("c-heron-power", "Heron Power, Antora, Peak Energy, Submer"), ("c-antora-energy", "Heron Power, Antora, Peak Energy, Submer"), ("c-peak-energy", "Heron Power, Antora, Peak Energy, Submer"), ("c-submer", "Heron Power, Antora, Peak Energy, Submer")]:
    L("bet-power", c, "Company to watch for bet 2", "FIN", q)
for c in ["c-tenstorrent", "c-inferact", "c-axelera"]:
    L("bet-fastai", c, "Company to watch for bet 3", "FIN", "Tenstorrent, Inferact (vLLM), Axelera AI.")
L("bet-motors", "c-mjbots", "Company to watch for bet 4", "FIN", "mjbots (open motor controllers) [S]")
for c in ["c-normal", "c-harmonic", "c-logical", "c-leanfro"]:
    L("bet-specs", c, "Company to watch for bet 5", "FIN", "Normal Computing (chips), Harmonic and Logical Intelligence, all with London roles; the Lean FRO, remote [S]")
L("c-lightmatter", "f-photonics", "Its market", "M8", "| Lightmatter, photonics |")

# ---------------------------------------------------------------- projects
L4, L3, L1 = "A study with a comparison group (L4).", "At least one named case where the proof is given as the reason (L3), or an employer says it uses it (L2).", "Only claims that it helps (L1). No hire because of it was found."


def pr(id, title, ev, note, why, refs, urls=()):
    N(id, "project", title, ev, note, why, refs, urls)


pr("p-test-chip", "90-day test: chip", "G", "1 March to 30 May 2027, about 4 hours a week. Write a one-page specification, design a small block, hide 10 bugs and see if your tests catch 8. Pass: a maintainer merges a fix or confirms a bug by day 90. Stop if there is no clean layout by day 45.", "A plan, not evidence. The pass marks are judgement. Two such tests plus the study pairs need about 14 hours a week, over the plan's limit of 10.", [("FIN", "**Start 1 March, end 30 May 2027.**"), ("FIN", "A maintainer merges a fix or confirms a bug")])
pr("p-test-converter", "90-day test: converter", "G", "1 March to 30 May 2027, about 4 hours a week. Publish predicted losses first, build a 12 V to 5 V converter, measure at 10 loads. Pass: an engineer you do not know uses or corrects the data in writing. No oscilloscope by day 14: do the data half only.", "A plan, not evidence. The pass marks are judgement. Two such tests plus the study pairs need about 14 hours a week, over the plan's limit of 10.", [("FIN", "**Start 1 March, end 30 May 2027.**"), ("FIN", "build a 12 V to 5 V converter"), ("FIN", "No access to an oscilloscope by day 14")])
pr("p-tinytapeout", "Tiny Tapeout chip", "W", "Have a small design made on a shared chip run. The next run closes 8 March 2027, with shipping estimated for 23 August. Delays are common. One tile, one kit and shipping cost €395, which is over the plan's loss limit.", L1, [("ATK", "| Tiny Tapeout TTIHP27a |"), ("S4", "the chip is a fair *exercise*, and its job value is **unproven**"), ("RES", "The chip run and the customs exam cost more than that")], ["tinytapeout.com/chips/", "app.tinytapeout.com/calculator"])
pr("p-janestreet", "Jane Street chip contest", "W", "Design contest closing 18 January 2027; about four designs will be made. Too soon to enter from scratch, but its public brief is good practice.", "Dates were opened at the source. Its value for a career is not shown.", [("ATK", "| Jane Street chip contest |"), ("FIN", "its public brief is good practice")], ["blog.janestreet.com/protocol-emulator"])
pr("p-opencore", "Bugs fixed in open chip cores", "G", "Find and report real bugs in open processor designs, or get on the riscv-formal or lowRISC contributor list.", "Suggested as proof for bet 1. Its effect was not measured.", [("FIN", "confirmed bugs in known open cores")], ["yosyshq.readthedocs.io/projects/riscv-formal"])
pr("p-lossdata", "Open loss-and-failure data set", "G", "Publish what your converter really loses, and what broke. Suggested as the main proof for bet 2.", "A suggestion. Nobody has measured whether it gets noticed.", [("FIN", "An open loss-and-failure data set")])
pr("p-magnet", "MagNet modelling challenge", "W", "A modelling contest for teams of 3-5, named as proof for bet 2. The 90-day test uses its open data. No 2027 dates were found.", SS, [("FIN", "the MagNet modelling challenge (teams of 3-5)")])
pr("p-ifec", "IEEE Future Energy Challenge", "W", "Named in the final report as proof for bet 2. No 2027 dates were found.", SS, [("FIN", "the IEEE Future Energy Challenge [S; no 2027 dates found]")])
pr("p-nanogpt", "nanoGPT speed record", "M", "Train a small AI model as fast as possible. The record fell from 45 to 1.43 minutes across 77 records by 36 people. Four were already shared with AI agents.", "The record table was opened at the source. One famous job followed, but that is one case.", [("ATK", "| nanoGPT speed record: 45 to 1.43 minutes, 36 people, 77 records |"), ("FIN", "Four of 77 were already shared with agents by March 2026")], ["github.com/KellerJordan/modded-nanogpt", "metr.org/notes/2026-04-21", "epoch.ai/data/nanogpt"])
pr("p-openai-code", "Merged work in vLLM or Tenstorrent", "G", "Get code accepted in the free software behind fast AI. Suggested as proof for bet 3.", "A suggestion; its effect was not measured.", [("FIN", "merged work in vLLM or Tenstorrent's open code")])
pr("p-motortable", "Public motor test table", "G", "A test rig and a results table that others submit motors to. Suggested as proof for bet 4.", "A suggestion; nothing like it was found.", [("FIN", "A public test rig and table that others submit motors to")])
pr("p-specfix", "Fixes to public specifications", "G", "Get corrections accepted in public specifications or Lean libraries. Suggested as proof for bet 5.", "A suggestion; its effect was not measured.", [("FIN", "Accepted fixes to public specifications or Lean libraries")])
pr("p-opensource", "Steady work on one open project", "M", "The best open route the reports found. A long record in one project beats many small fixes. About 10-14% of lasting newcomers join the core team. Choose a project whose owner hires.", L3, [("SKL", "**Steady work on one open-source project**"), ("SKL", "a long record in one project beats many small fixes")], ["arxiv.org/abs/2604.22120"])
pr("p-gsoc", "Google Summer of Code", "M", "Paid open-source summer. Applications run 15-30 March 2027. 7.5% of applicants got in last year. Good if you already contribute to a project.", "A matched study links it to joining core teams, but for jobs there are only claims.", [("SKL", "| **Google Summer of Code** |"), ("FIN", "Summer of Code applications run 15-30 March")], ["developers.google.com/open-source/gsoc/timeline", "arxiv.org/abs/2604.22120"])
pr("p-supervised", "Research with a supervisor", "S", "The best-supported route to graduate study: long work, 10 or more hours a week, with someone who can write about you.", L4 + " It covers graduate training in general, not PhD entry alone.", [("SKL", "| **Research with a supervisor** |"), ("S4", "Long research work with a supervisor who writes a letter")])
pr("p-placement", "Paid placement", "M", "A paid placement or apprenticeship. The skills report says to seek this first. It gives the first real experience that employers say is missing.", L4 + " But only one US programme.", [("SKL", "| **Paid placement** |")], ["doi.org/10.3102/01623737231199985"])
pr("p-codeforces", "Codeforces rank", "M", "Programming contests. 2.95% of active users are at 1900 or more and 0.38% at 2400 or more. Good training, weak proof alone.", "Counts read live; some trading firms say they look (L2).", [("LIV", "| Rating 1900 or more today | 2.95% |"), ("SKL", "| **Codeforces** |")])
pr("p-icpc", "ICPC and CodeFest", "M", "Supervised programming contests for students. About 0.6% reach the finals. Trading firms sponsor them.", "Employers say they use it (L2), seen in search summaries.", [("SKL", "| **Supervised contests (ICPC, CodeFest)** |")], ["codeforces.com/blog/entry/159985", "codeforces.com/blog/entry/159358"])
pr("p-kaggle", "Kaggle", "M", "Machine-learning contests. 414 people hold the top rank. A medal predicts performance mostly in its first year, so recent results matter.", "The rank count and a study of medals were opened at the source. Job evidence is a few old cases.", [("LIV", "**414** competition grandmasters"), ("ATK", "| Kaggle medals: predictive value is mostly in the first year |")], ["arxiv.org/abs/2608.17111"])
pr("p-prosperity", "IMC Prosperity", "M", "Trading contest for students. The top 25 of 12,600 or more teams get noticed. It wins an interview, not a job.", L3, [("SKL", "| **IMC Prosperity** (trading) |")], ["imc.com/us/corporate-news/prosperity-4"])
pr("p-papers", "Research papers", "M", "Top AI conferences accept 24-27%. Useful together with a letter, weak alone. Never pay to publish.", L3, [("SKL", "| **Papers** | 24-27% accepted at top AI conferences")], ["blog.neurips.cc/2026/12/04", "blog.iclr.cc/2026/03/31"])
pr("p-blog", "Technical blog", "M", "Works as a record of a result. Takes 1-2 years.", "One or two named cases (L3), and people who say it got them nothing.", [("S4", "| Technical blog | Unknown | $0; 1-2 years |")], ["blog.boot.dev/jobs/do-you-need-to-blog"])
pr("p-video", "Technical videos", "W", "Unproven for jobs. Use them to show checkable work. Only 7-13% of random videos pass 1,000 views, and a small channel typically earned $88 in its first month of adverts and $32 in its sixth.", "Mostly claims, one named case. Most figures come from firms that sell to creators.", [("SKL", "| **Technical video** |"), ("SKL", "Only 7-13% of random videos pass 1,000 views")], ["air.io/en/air-data-findings"])
pr("p-showhn", "Posting on Hacker News", "M", "'Look what I made' posts rose from 950 in November 2022 to 4,456 in November 2026, but those with 100 or more points only went from 61 to 75. The chance per post fell from about 1 in 16 to 1 in 60.", "Counted from the official interface. Points are not jobs.", [("SKL", "**Posting your project online is getting more crowded [F, live check].**"), ("LIV", "fell from about 1 in 16 to 1 in 60")])
pr("p-bounty", "Security bug rewards", "W", "Shrinking and flooded with AI reports. Only claims that it leads to jobs.", "Claims only (L1) for jobs.", [("SKL", "| **Security bug rewards** |")])
pr("p-stackoverflow", "Answering on Stack Overflow", "X", "Drop it. 757 questions were asked in November 2026, against 207,000 in a month at its peak.", "The site has emptied out.", [("SKL", "| **Stack Overflow** |")], ["fourweekmba.com/ai-stack-overflow", "datahub.io/blog/stack-overflow-collapse"])
pr("p-energyarena", "Energy-Arena forecasts", "G", "Forecast electricity prices every day on a live public scoreboard, for $0. An estimated 10-20% of starters would beat the simple baseline for 90 days. The final report dropped forecasting as a main bet.", "The site is live; the odds are a guess.", [("RES", "Daily electricity price forecasts on a live public benchmark (Energy-Arena)")], ["energy-arena.org"])
pr("p-antibiotic", "Antibiotic prediction challenge", "G", "Predict how drug-like molecules behave, scored on hidden data. Ends March 2027. Under 10% odds of a top-tenth result for a beginner.", "The odds are an estimate.", [("RES", "Antibiotic prediction challenge (Phare Bio and OpenADMET)")], ["fraserlab.com/2026/12/15"])
pr("p-acx", "ACX and Metaculus forecasting", "G", "A forecasting contest plus a public record of 100 resolved questions. About 10% odds of a top-tenth finish. Bots now forecast almost as well.", "The odds are an estimate.", [("RES", "2027 ACX/Metaculus contest, plus a public record of 100 resolved questions")], ["astralcodexten.com/p/suggest-questions"])
pr("p-replication", "Re-run a published paper", "G", "Repeat a study with the Institute for Replication and get a published report with your name. Shows care more than originality.", "The odds are an estimate.", [("RES", "Re-run a published paper with the Institute for Replication")])
pr("p-redteam", "Break an AI in a scored contest", "G", "Get one accepted break in a red-team contest and publish it. Guessed odds of 10-25%. No 2027 round announced.", "The odds are a guess.", [("RES", "Get one break accepted in a scored red-team contest and publish it")])
pr("p-filings", "Study leaders' trades from filing date", "G", "A real research gap: what happens to shares after the public learns of a congressional leader's trade. Costs $0 and 80-150 hours. No formal judge.", "The gap is real in the reports; the odds are not known.", [("RES", "returns of congressional leaders' trades from the **filing date**")])
pr("p-lunar", "Lunar X-view challenge", "G", "European Space Agency contest, open to 31 March 2027. Odds not known.", "The rules were cited, but no odds are known.", [("RES", "European Space Agency Lunar X-view, open to **31 March 2027**")], ["kelvins.esa.int/lunar-x-view"])
pr("p-customs", "US customs broker exam", "M", "Next exam 5 May 2027. 12-30% passed the last four. About $390, which is over the plan's loss limit. It helps mainly in the US.", "Pass rates are reported facts from the last four exams.", [("RES", "US customs broker exam, **5 May 2027**"), ("RES", "The chip run and the customs exam cost more than that")])
pr("p-datastory", "Original data story", "G", "One story with open code, entered in an open contest. About 3% were shortlisted in one contest.", "The odds are an estimate.", [("RES", "One original data story with open code, entered in an open contest")])

for b, ps in {"bet-chips": [("p-test-chip", "Its 90-day test", "## 90-day test of bets 1 and 2"), ("p-opencore", "Proof for bet 1", "confirmed bugs in known open cores"), ("p-tinytapeout", "Proof for bet 1: a working chip", "typical shared runs carry only 76-316 designs")],
              "bet-power": [("p-test-converter", "Its 90-day test", "## 90-day test of bets 1 and 2"), ("p-lossdata", "Proof for bet 2", "An open loss-and-failure data set"), ("p-magnet", "Proof for bet 2", "the MagNet modelling challenge"), ("p-ifec", "Proof for bet 2", "the IEEE Future Energy Challenge")],
              "bet-fastai": [("p-nanogpt", "Proof for bet 3", "**Proof.** The [nanoGPT speed record]"), ("p-openai-code", "Proof for bet 3", "merged work in vLLM or Tenstorrent's open code")],
              "bet-motors": [("p-motortable", "Proof for bet 4", "A public test rig and table that others submit motors to")],
              "bet-specs": [("p-specfix", "Proof for bet 5", "Accepted fixes to public specifications or Lean libraries")]}.items():
    for p, why, q in ps:
        L(b, p, why, "FIN", q)
L("p-opencore", "c-lowrisc", "Its contributor list counts as proof", "FIN", "or lowRISC contributor list")
L("p-openai-code", "c-tenstorrent", "Its code is open to contributions", "FIN", "merged work in vLLM or Tenstorrent's open code")
L("p-openai-code", "c-inferact", "The company behind vLLM", "FIN", "Tenstorrent, Inferact (vLLM), Axelera AI.")
L("p-janestreet", "c-janestreet", "Runs the contest", "ATK", "| Jane Street chip contest |")
L("p-janestreet", "bet-chips", "Its brief is good practice for chip work", "FIN", "The Jane Street chip contest closes 18 January, too soon, but its public brief is good practice")
L("p-test-converter", "p-magnet", "The test fits a simple model to open MagNet data", "FIN", "fit a simple model to open MagNet data")
L("p-gsoc", "p-opensource", "A way in, if you already contribute", "SKL", "Good if you already contribute")
L("p-prosperity", "c-imc", "Runs the contest", "SKL", "| **IMC Prosperity** (trading) |")
L("p-prosperity", "s-trading", "Best-documented route into trading", "SKL", "Best-documented trading route")
L("p-kaggle", "c-nvidia", "Employs some top Kaggle people", "SKL", "414 top-rank holders (January 2027, live) | Nvidia, H2O, Rist")
L("p-kaggle", "c-h2o", "Employs some top Kaggle people", "SKL", "414 top-rank holders (January 2027, live) | Nvidia, H2O, Rist")
L("p-icpc", "c-janestreet", "Finalists enter its hiring process", "S3", "Finalists enter hiring processes at Jane Street")
L("p-icpc", "c-imc", "Finalists enter its hiring process", "S3", "Finalists enter hiring processes at Jane Street, Citadel, Optiver, HRT, IMC")
L("p-codeforces", "s-trading", "Some trading firms look at it", "SKL", "| **Codeforces** | 3% are at 1900 or more")
L("p-opensource", "c-zed", "Hired people through their contributions", "S4", "has published two articles on staff")
L("p-bounty", "s-pentest", "A public record of finding security bugs", "SKL", "| **Security bug rewards** |")
for p, q in [("p-opensource", "**Steady work on one open-source project**"), ("p-gsoc", "| **Google Summer of Code** |"), ("p-supervised", "| **Research with a supervisor** |"), ("p-placement", "| **Paid placement** |"), ("p-codeforces", "| **Codeforces** |"), ("p-icpc", "| **Supervised contests (ICPC, CodeFest)** |"), ("p-kaggle", "| **Kaggle** |"), ("p-prosperity", "| **IMC Prosperity** (trading) |"), ("p-papers", "| **Papers** |"), ("p-video", "| **Technical video** |"), ("p-bounty", "| **Security bug rewards** |"), ("p-stackoverflow", "| **Stack Overflow** |"), ("p-tinytapeout", "| **A chip or other hardware** |"), ("p-showhn", "**Posting your project online is getting more crowded")]:
    L(p, "f-proof", "One of the routes compared", "SKL", q)
L("p-blog", "f-proof", "One of the routes compared", "S4", "| Technical blog | Unknown | $0; 1-2 years |")
for p, q in [("p-energyarena", "| Power and energy | Daily"), ("p-antibiotic", "| Medicine and data |"), ("p-acx", "| Economics and forecasting |"), ("p-replication", "| Risk, insurance, policy |"), ("p-redteam", "| AI testing |"), ("p-filings", "| Investing and disclosures |"), ("p-lunar", "| Space and mapping |"), ("p-customs", "| Trade and shipping |"), ("p-datastory", "| Data journalism |")]:
    L(p, "f-proof", "One of the one-year proof projects", "RES", q)
L("p-video", "f-video", "What the video report looked at", "SKL", "## 6. What content has unmet demand?")
L("p-energyarena", "f-grid", "Forecasts power prices", "RES", "| Power and energy | Daily electricity price forecasts")

# ---------------------------------------------------------------- signals: own checks and rechecked claims
def sg(id, title, ev, note, why, refs, urls=()):
    N(id, "signal", title, ev, note, why, refs, urls)


OPEN = "Opened and read or counted at the source."
sg("g-usperson", "Most US adverts here need US status", "S", "58% of live adverts at 39 firms (1,995 of 3,469) use US-person, US-citizen or ITAR wording, and 20% mention a clearance. Unless you are a US citizen or green-card holder, much of that company list is probably closed to you.", "Counted over every live advert. It counts words, not final verdicts.", [("ATK", "**58% of live adverts (1,995 of 3,469) use US-person, US-citizen or ITAR wording.**")])
sg("g-experience", "Experience decides pay", "S", "Of adverts asking for 1-2 years, 5% were over $174,000. At 8 or more years, 70% were. Counted over 2,777 priced jobs.", "Counted from live job boards, and the sums were redone. An advert is not a hire.", [("MON", "**Experience decides it.**"), ("ATK", "5.5% / 13.8% / 39.5% / 70.2%")])
sg("g-contracts", "US defence money goes to old giants", "S", "Missile contracts rose from $10.9bn in 2015 to $47.7bn in 2026, but the top three groups took 87%. Ships 69%, radar 60%. Almost no use for choosing a direction.", OPEN, [("ATK", "The top three groups took 87% of missile contracts"), ("ATK", "close to no value for choosing a direction here")])
sg("g-aiproofs", "AI proves code cheaply", "S", "AI agents proved all 1,325 theorems in one contest set, in a median 3.2 minutes and for $1.17 each.", "The paper's abstract was opened. One benchmark.", [("ATK", "agents proved all 1,325 theorems in one contest set")], ["arxiv.org/abs/2610.03994"])
sg("g-aikernels", "AI writes fast GPU code", "M", "Agent-written code beat a contest's best agent entry. But the best plain model reached only about 10% of what the hardware allows on production work. A specialised agent matched hand-tuned code in one case.", "Abstracts were opened; the results point both ways.", [("ATK", "agent-written kernels beat a contest's best agent entry")], ["arxiv.org/abs/2608.14560", "arxiv.org/abs/2607.14541"])
sg("g-aispecs", "AI writes specifications too", "M", "80 of 161 official specifications in one benchmark were arguably wrong. But AI agents in the same study wrote arguably valid ones for up to 98.8%. This moved bet 5 to last.", "The abstract was opened. One benchmark of small problems.", [("ATK", "Specifications: 80 of 161 official ones in a benchmark were arguably wrong")], ["arxiv.org/abs/2605.23772"])
sg("g-aiforecast", "AI matches trained energy forecasts", "M", "General models match or beat one trained on the same weather data. So energy forecasting was dropped as a main bet.", "The abstract was opened.", [("ATK", "Energy forecasting: general models match or beat a trained one")], ["arxiv.org/abs/2611.07784"])
sg("g-silicon", "Fewer chips work first time", "M", "Only 5% of chip teams in a survey said their chip worked first time in 2026, against 14.4% in 2024.", "Opened, but it is a survey by a tool seller. It proves neither a cause nor a shortage.", [("ATK", "| First-silicon success 5% in 2026, 14.4% in 2024 |")], ["blogs.sw.siemens.com/verificationhorizons/2026/09/08"])
sg("g-lean", "Lean papers jump", "S", "Papers mentioning 'Lean 4' went from 83 in 2025 to 1,474 in 2026. That shows interest, not jobs.", "Counted on arXiv.", [("ATK", "| Papers using \"Lean 4\": 83 in 2025, 1,474 in 2026 |")])
sg("g-oss12", "Who becomes a core contributor", "S", "In one matched study, 12.1% of people who joined through an event reached a project's core, against 9.6% of others. Steady early activity goes with staying longer.", "The abstract of a matched study was opened.", [("ATK", "event entrants reach the core 12.1% against 9.6%"), ("FIN", "about 10-12% of open-source newcomers reached the core")], ["arxiv.org/abs/2604.22120"])
sg("g-topcoauthor", "Working with a top scientist helps", "S", "Junior researchers who wrote a paper with a top scientist did better for the rest of their careers than matched peers. Those from less famous universities gained most.", "The abstract of a matched study was opened. It shows a link, not proof of cause.", [("FIN", "Junior researchers who wrote a paper with a top scientist did better")], ["pubmed.ncbi.nlm.nih.gov/31729362"])
sg("g-randomimpact", "Your best work can come any time", "S", "A scientist's biggest paper is equally likely to be any one in their sequence. So make many serious attempts.", "The abstract was opened. It covers scientists only.", [("FIN", "a scientist's biggest paper is equally likely to be any one in their sequence")], ["pubmed.ncbi.nlm.nih.gov/27811240"])
sg("g-odds", "Odds of becoming pivotal", "G", "A guess: 0.1-2% even after years of steady work. 10-25% for becoming a recognised core contributor in one niche in 3-5 years. No study was found.", "Labelled as the author's estimate. Merged work within a year would raise it; no outside use would lower it.", [("FIN", "My guess is **0.1-2% [E]**")])
sg("g-survivor", "Only winners were studied", "S", "Nobody who did the same things and failed could be compared. So no habit, rank or project here is proven to cause success. Read every success story with this in mind.", "A limit the reports state about themselves.", [("SKL", "**The biggest weakness.** Only winners were studied."), ("FIN", "Most evidence is stories about winners")])
sg("g-hours", "'10,000 hours' is false as a rule", "S", "The best violinists averaged 8,224 hours and the good ones 9,844; the weakest group had 4,558. Hours separate the serious from the rest, not the best from the good.", "A repeat study that was read in full.", [("SKL", "| \"10,000 hours\" | False as a rule.")], ["doi.org/10.1098/rsos.190327"])
sg("g-beginners", "The first experience is the hard part", "M", "Where there is evidence, employers mostly lack experienced or certified people, not beginners.", "Seen across many skills, mostly in search summaries.", [("SKL", "**Where there is evidence, employers mostly lack experienced or certified people, not beginners.**")])
sg("g-powervideo", "Advanced power courses are small", "W", "139,680 sign-ups for a beginner power electronics course, 4,600 for an advanced one. Demand for videos on real measurements and failures is unproven.", "One platform, courses of different ages, search summaries.", [("SKL", "139,680 sign-ups for a beginner course, 4,600 for an advanced one")], ["coursera.org/learn/power-electronics", "coursera.org/learn/current-modecontrol"])
sg("g-again", "Spending booms rarely repeat", "S", "After a year when an industry's capital spending jumped 15% or more, it did so again only 35% of the time. In any year the chance is 29%.", "The report's own count from raw US filings.", [("MON", "it did so again only 35% of the time")])
sg("g-builtnotannounced", "Announced is not built", "S", "Only 13% of US power capacity that asked for a grid connection in 2000-2020 was running by 2025.", "A reported fact used as a base rate in two reports.", [("RES", "**Announced is not built.**"), ("TRD", "13% of US power capacity")])
sg("g-memory", "Memory prices near a turn", "G", "The report expects memory-chip prices to fall in at least one quarter of 2027, with a 65% chance. Long contracts may hold them up.", "A dated prediction, based on judgement.", [("RES", "Memory-chip prices are near a turn"), ("RES", "| G3 | Ordinary DRAM contract prices fall")])
sg("g-hormuz", "The Hormuz oil shock", "M", "A war shut most oil traffic through the Strait of Hormuz in 2026. Brent oil ended the year near $90, up 48%.", "Reported facts, mostly read as search summaries.", [("RES", "a war that shut most of the oil traffic through the Strait of Hormuz"), ("RES", "Brent ended near $90, up 48% in 2026")])
# forecasting signals
sg("g-fastgrowers", "Fast-growing countries stay fast", "S", "The one signal that clearly worked. Past five-year growth points to the next five, with many exceptions.", "Own test on opened data; it held in both halves and after an attack.", [("SIG", "| T11 | Past 5-year growth -> next 5 years |")])
sg("g-hottopics", "Hot research topics stay warm", "M", "Topics growing fast now often still grow four years later: 41-49% of the hottest fifth stay there, against 20% by luck. It says nothing about jobs or profits.", "Promising, but only for research activity, and weaker after a gap.", [("SIG", "| T12 | Research field growing fast"), ("TRD", "**Growth tends to last. Speeding up tells you nothing extra.**")])
sg("g-yieldcurve", "US yield curve", "M", "When short interest rates rise above long ones, a US recession has often followed. Good long record, but it was wrong in 1966 and 2022 and has lost to a plain average since 1998. No use abroad.", "Own test on opened data: good overall, bad recently.", [("SIG", "| B1 | US yield curve -> recession within 12 months |"), ("RES", "US yield curve for recession risk")])
sg("g-crashwarning", "Industry boom as crash warning", "M", "After an industry doubled in two years and beat the market by 100 points, 37% then fell 40% or more, against 10% normally. Useful about crashes, not about timing. Computer hardware was in such a boom in October 2026.", "Own test on opened data; the range is wide, 24-50%.", [("SIG", "| B5 | Industry up over 100% in 2 years"), ("SIG", "computer hardware, up 147% in two years")])
sg("g-sahm", "Sahm rule", "W", "Spots a US recession 2-3 months after it starts. A detector, not a forecast. It gave a false alarm in 2024.", "Own test on opened data: it does not predict.", [("SIG", "| B2 | Sahm rule, real-time figures |")])
sg("g-sharepatterns", "Famous share patterns", "X", "Six well-known ways to beat the market earned about 5.9% a year before they were published and 1.9% after, before costs. None is reliably above zero.", "Own test on opened data: none passes.", [("SIG", "| B3 | Six famous share patterns after publication |")])
sg("g-congress", "Copying Congress", "X", "Members of Congress have not beaten the market as a group since 2012. Half in each party's copy fund roughly matched the index.", "Several studies and live copy funds, mostly read as summaries.", [("RES", "| Members of Congress | No, as a group since 2012 | **Fails.**")], ["equibles.com/research/what-happens-after-congress"])
sg("g-13f", "Copying big funds (13F)", "W", "Filings arrive up to 45 days late. A fund that copies hedge funds trailed the index by about 3 points a year since 2012.", "Not tested on raw data; mostly search summaries.", [("RES", "| Big funds (13F, up to 45 days late) |")])
sg("g-investboom", "Investment boom as a growth sign", "X", "It passed the first test, then vanished when compared with a simple rival. Lesson: always test against a simple rival.", "Own test on opened data.", [("SIG", "| T9 | Investment boom -> growth next 3 years |")])
for g in ["g-fastgrowers", "g-hottopics", "g-yieldcurve", "g-crashwarning", "g-sahm", "g-sharepatterns", "g-congress", "g-13f", "g-investboom"]:
    L(g, "f-forecast", "One of the signals tested", "RES", {"g-fastgrowers": "Fast-growing countries staying fast", "g-hottopics": "Hot research fields", "g-yieldcurve": "US yield curve for recession risk", "g-crashwarning": "An industry boom as a crash warning", "g-sahm": "Sahm rule (it notices recessions", "g-sharepatterns": "Six famous share patterns, since they were published", "g-congress": "Copying Congress. Insider selling.", "g-13f": "13F copying", "g-investboom": "Investment booms or ordinary credit growth as a growth signal"}[g])
L("g-again", "f-forecast", "Another own test of a signal", "MON", "**\"Rising\" is not \"will keep rising\".**")
L("g-crashwarning", "f-ai", "AI hardware was in such a boom in October 2026", "SIG", "computer hardware, up 147% in two years")
L("g-memory", "f-ai", "This prediction leans on the AI boom", "RES", "G3, C1, C2 and F1 lean on the AI boom")
L("g-hormuz", "f-economy", "One of two forces behind 2026", "RES", "**Two forces drove 2026: AI building, and a war")
L("g-congress", "p-filings", "The project would test what is still untested here", "RES", "**Untested** from the date the public finds out")
L("bet-chips", "g-silicon", "Evidence for the bet", "FIN", "Only 5% of chip teams in an industry survey said")
L("s-verif", "g-silicon", "The same survey; it does not show a shortage of people", "S1", "do *not* support a simple")
L("bet-power", "t-C4", "Evidence for the bet", "FIN", "Texas requires grid-steadying")
L("bet-power", "t-G6", "Evidence: US electrical adverts rose 37% in a year", "FIN", "US electrical engineering adverts rose 37% in a year")
L("bet-power", "g-powervideo", "Shows how small the advanced audience may be", "SKL", "| Power electronics with real measurements and failures |")
L("g-powervideo", "f-video", "One of the video topics checked", "SKL", "| Power electronics with real measurements and failures |")
L("bet-fastai", "g-aikernels", "Cuts both ways for this bet", "FIN", "The best plain AI model got only about 10%")
L("s-gpu", "g-aikernels", "AI is taking over parts of this skill", "FIN", "such as writing proofs and tuning GPU code")
L("bet-specs", "g-aiproofs", "Why proving is no longer the hard part", "FIN", "AI agents proved every theorem in one contest set for about $1.17 each")
L("s-formal", "g-aiproofs", "AI is taking over the proving part", "FIN", "such as writing proofs and tuning GPU code")
L("bet-specs", "g-aispecs", "Brings this bet close to being disproved", "FIN", "**This is close:** in that second study")
L("bet-specs", "g-lean", "Evidence of growing interest", "FIN", "Papers naming \"Lean 4\" went from 83 to 1,474")
L("bet-specs", "t-A6", "Few outside buyers were found", "FIN", "Few outside buyers found so far")
L("p-energyarena", "g-aiforecast", "Why forecasting was dropped as a main bet", "FIN", "energy forecasting (general AI models now match trained ones)")
L("g-oss12", "p-opensource", "The best base rate found for this route", "FIN", "about 10-12% of open-source newcomers reached the core")
L("g-oss12", "p-gsoc", "Summer of Code is one of the events studied", "ATK", "Open-source cohort: event entrants reach the core 12.1%")
L("g-oss12", "g-odds", "The second guess leans on this study", "FIN", "The second leans on one study where about 10-12%")
L("g-topcoauthor", "p-supervised", "Choose a graduate school by supervisor", "FIN", "Choose a graduate school by supervisor")
L("p-supervised", "bet-chips", "Use bets 1 and 2 as proof when applying", "FIN", "Choose a graduate school by supervisor, using bets 1 and 2 as proof")
L("p-supervised", "bet-power", "Use bets 1 and 2 as proof when applying", "FIN", "Choose a graduate school by supervisor, using bets 1 and 2 as proof")
L("g-randomimpact", "g-odds", "A reason to make many serious attempts", "FIN", "so make many serious attempts")
L("g-beginners", "p-placement", "It gives the experience that is missing", "S4", "it gives the experience that employers say is missing")
L("g-beginners", "g-experience", "Both show that experience is what gets paid", "MON", "**Experience decides it.**")
L("g-survivor", "f-learning", "The biggest weakness of this research", "SKL", "**The biggest weakness.** Only winners were studied.")
L("g-survivor", "f-proof", "No rank or project is proven to cause influence", "FIN", "**No study shows** that ranks, videos, chips or open-source work *cause* influence")
L("g-hours", "f-learning", "A popular claim that failed the check", "SKL", "| \"10,000 hours\" | False as a rule.")
L("g-contracts", "f-defence", "Checks where the defence money goes", "ATK", "**The money goes to old giants.**")
L("g-contracts", "f-ships", "Covers ship contracts too", "ATK", "69% of ships and 60% of radar")
L("g-usperson", "f-defence", "Why the final report dropped defence and space", "FIN", "I dropped defence and space (58% of the live adverts checked use US-person wording)")
L("g-usperson", "f-space", "Why the final report dropped defence and space", "FIN", "I dropped defence and space (58% of the live adverts checked use US-person wording)")
L("g-builtnotannounced", "f-grid", "Base rate for grid connections", "RES", "**Announced is not built.**")

# ---------------------------------------------------------------- people
SW = "One success story, seen only in search summaries. Nobody counted the people who did the same and got nowhere."


def pe(id, title, note, refs, urls=(), ev="W", why=SW):
    N(id, "person", title, ev, note, why, refs, urls)


pe("h-jordan", "Keller Jordan", "Published the Muon training method in late 2024 as a speed record and a blog post, not a paper, and joined OpenAI that December. They already had a public record of fast-training work.", [("S4", "Keller Jordan published the Muon training method")], ["36kr.com/p/3338821439222025"])
pe("h-gerganov", "Georgi Gerganov", "Made llama.cpp, free software that runs AI models on ordinary computers. Their team joined Hugging Face in February 2026. The report calls this route very rare.", [("S4", "Georgi Gerganov's llama.cpp team joined Hugging Face")], ["simonwillison.net/2026/Feb/20"])
pe("h-kwon", "Woosuk Kwon", "vLLM began as a side project to speed up a slow lab demo, released as open code. Did a PhD at Berkeley with adviser Ion Stoica.", [("S2", "| **Woosuk Kwon**, vLLM")], ["raysummit23.anyscale.com"])
pe("h-paszke", "Adam Paszke", "As a first-year student, wrote blog posts explaining how Torch worked inside, then asked for an internship. First author of the PyTorch paper.", [("S2", "| **Adam Paszke**, PyTorch")], ["thenewstack.io/official-pytorch", "hub.baai.ac.cn/view/29924"])
pe("h-lattner", "Chris Lattner", "Began LLVM in 2000 as a student. Apple hired them in 2005 to finish it for products.", [("S2", "| **Chris Lattner**, LLVM")], ["podscripts.co/podcasts/lex-fridman"])
pe("h-olah", "Chris Olah", "With no degree, got a Google Brain internship after independent research and a widely read blog. The blog's exact role is second-hand.", [("S4", "Chris Olah, with no degree, got a Google Brain internship")], ["80000hours.org/podcast"])
pe("h-steinberger", "Peter Steinberger", "Joined OpenAI after their own open project, OpenClaw. The report calls this route very rare.", [("S4", "Peter Steinberger joined OpenAI after OpenClaw")], ["theregister.com/2026/02/16"])
pe("h-katz", "Ben Katz", "Their open low-cost robot actuator, a master's thesis, was built on by others. They went on to Boston Dynamics.", [("FIN", "Ben Katz's open low-cost actuator, a master's thesis")])
pe("h-zeloof", "Sam Zeloof", "Made a working chip in a garage in 2018, then co-founded a chip company with Jim Keller in 2022. No source says the chip or the videos were the reason.", [("S4", "Sam Zeloof made a working chip in a garage in 2018"), ("S5", "No source says Keller found him through video")], ["en.wikipedia.org/wiki/Sam_Zeloof"])
pe("h-eater", "Ben Eater", "Builds computers on breadboards on video and sells kits. About 1.4m subscribers on one tracker. Had teaching experience and a product first.", [("S5", "| **B. Ben Eater**")], ["eater.net/about"])
pe("h-musa", "Aaed Musa", "Grew a robot-building channel from a handful to hundreds of thousands of subscribers while a student. Later job not found.", [("S5", "| **B. Aaed Musa** (robots)")], ["engineering.purdue.edu/ME/news/2026"])
pe("h-sanderson", "Grant Sanderson", "Makes the maths channel 3Blue1Brown. The channel began as a way to practise coding. Worked at Khan Academy after a talent search, not because of the channel.", [("S2", "| **Grant Sanderson**"), ("S4", "the sources credit a talent search, not his channel")], ["3blue1brown.com/faq"])
pe("h-consul", "Anant Consul", "Won IMC's trading contest on a third try, got an interview, passed it and became an intern. The win bought an interview, not a job.", [("S3", "| **Anant Consul** won Prosperity 3 on a third try")], ["imc.com/eu/articles/from-prosperity"], why="One named case, told by the employer's own marketing.")
pe("h-fenner", "Bennet Fenner", "Found the Zed code editor in 2023, contributed, interned in March 2024 and joined in April.", [("S4", "Bennet Fenner found Zed in 2023")], ["zed.dev/blog/hired-through-github-part-2"])
pe("h-pushkarev", "Denis Pushkarev", "The other side of open source. Left a well-paid job to maintain core-js, code much of the web uses, and reported about $400 for a month of about 250 hours.", [("S4", "Denis Pushkarev left a well-paid job to maintain core-js")], ["github.com/zloirock/core-js"], "M", "Their own account was read in full. It is self-reported.")
pe("h-cairo", "Hannah Cairo", "Disproved a 40-year-old maths conjecture, posted it in February 2025 and began a PhD that autumn without a degree. Only two universities were reported willing to admit them.", [("S4", "disproved a 40-year-old conjecture"), ("SKL", "Only two universities were reported willing")], ["cmns.umd.edu/news-events"])
pe("h-henkel", "Christof Henkel", "Reached number 1 on Kaggle and now works on NVIDIA's Kaggle team. Says the top title took 4,000 hours and number 1 over 10,000, after a maths doctorate.", [("S2", "| **Christof Henkel**"), ("S2", "over 10,000 hours to eventually reach #1 overall")], ["blogs.nvidia.com/blog/2023/10/23"])
pe("h-xu", "Guanshuo Xu", "Former Kaggle number 1. PhD in electrical engineering; worked at H2O.ai after contest results.", [("S2", "| **Guanshuo Xu**")], ["h2o.ai/blog/what-it-takes"])
pe("h-singer", "Philipp Singer", "Former Kaggle number 1. PhD in computer science; worked at H2O.ai after contest results.", [("S2", "| **Philipp Singer**")], ["h2o.ai/blog/meet-the-data-scientist"])
pe("h-korotkevich", "Gennady Korotkevich", "The contest programmer 'tourist'. Started at about 6-8; both parents are university programmers.", [("S2", "| **Gennady Korotkevich**"), ("LIV", "Two accounts have ever reached 4000")], ["en.wikipedia.org/wiki/Gennady_Korotkevich"])
pe("h-qi", "Benjamin Qi", "Contest programmer 'Benq'. Olympiad winner in 2018 and 2019, then MIT. Later led a free study guide.", [("S2", "| **Benjamin Qi**")], ["ioinformatics.org/interview"])
pe("h-lopez", "Santiago Lopez", "The one clear self-taught case. Started security bug hunting at 16; the first reward, $50, came a year later. 6-7 hours a day.", [("S2", "| **Santiago Lopez**"), ("S2", "| Entirely self-taught | 1 clear case (Lopez)")], ["hackerone.com/blog/trytohack"])
pe("h-wildeford", "Peter Wildeford", "Forecaster. Placed 20th, 12th and 12th, then 1st across four yearly contests.", [("S2", "| **Peter Wildeford**")], ["x.com/peterwildeford"])
pe("h-norvig", "Peter Norvig", "Said in 2015 that contest winners did worse at work at Google. Later said the effect went away with more data. Do not repeat the original claim.", [("S2", "| Contest winners are worse at work |")], ["gwern.net/doc/www/news.ycombinator.com"], why="Seen as a summary of an archived comment.")
pe("h-kolar", "Johann Kolar", "Won the IEEE Medal in Power Engineering in 2025. PhD in Vienna; known for the Vienna Rectifier, a power converter, in 1993.", [("S2", "| **Johann Kolar**"), ("S2", "8 Fang Zheng Peng (2026), Johann Kolar (2025)"), ("S2", "| IEEE Medal in Power Engineering |")], ["iten.ieee-ies.org/announcement/2025"])
pe("h-peng", "Fang Zheng Peng", "Won the IEEE Medal in Power Engineering in 2026. PhD at Nagaoka; known for the 2003 Z-source paper.", [("S2", "| **Fang Zheng Peng**"), ("S2", "8 Fang Zheng Peng (2026), Johann Kolar (2025)"), ("S2", "| IEEE Medal in Power Engineering |")], ["engineering.pitt.edu/people"])
L("h-jordan", "p-nanogpt", "Their training method set speed records", "S4", "as a speed record and a blog post")
L("h-jordan", "c-openai", "Joined in December 2024", "S4", "joined OpenAI that December")
L("h-jordan", "bet-fastai", "Breakout story for this bet", "FIN", "Keller Jordan published a training method as a blog post and speed record, then joined OpenAI")
L("h-jordan", "p-blog", "Published as a blog post, not a paper", "S4", "as a speed record and a blog post, not a paper")
L("h-gerganov", "c-hf", "Their team joined", "S4", "llama.cpp team joined Hugging Face")
L("h-gerganov", "p-opensource", "Noticed through their own open project, which is very rare", "S4", "**Noticed through an own project (L3, very rare).**")
L("h-steinberger", "c-openai", "Joined after an open project", "S4", "Peter Steinberger joined OpenAI after OpenClaw")
L("h-steinberger", "p-opensource", "Noticed through their own open project, which is very rare", "S4", "**Noticed through an own project (L3, very rare).**")
L("h-kwon", "c-inferact", "Started vLLM, the software behind it", "S2", "inferact-building-the-infrastructure-that-runs-modern-ai")
L("h-kwon", "bet-fastai", "Breakout story for this bet", "FIN", "the vLLM team raised $150m [S]")
L("h-kwon", "p-supervised", "Helped by an adviser and a top lab", "S2", "Adviser Ion Stoica and his lab")
L("h-paszke", "p-blog", "Blog posts got them noticed", "S2", "Blog posts explaining how Torch worked inside")
L("h-lattner", "p-supervised", "Helped by adviser Vikram Adve", "S2", "Adviser Vikram Adve")
L("h-lattner", "s-gpu", "Built LLVM, a compiler", "S2", "First author of the main paper for PyTorch, vLLM and DeepSpeed; (b) first named winner for LLVM")
L("h-olah", "p-blog", "A widely read blog came before the internship", "S4", "independent research and a widely read blog")
L("h-katz", "bet-motors", "The main example for this bet", "FIN", "Ben Katz's open low-cost actuator, a master's thesis")
L("h-zeloof", "c-fab2", "Co-founder", "S4", "Atomic Semi, his company with chip designer Jim Keller")
L("h-zeloof", "p-video", "Good videos, but no source says they were the cause", "S5", "| Brian Douglas, Sam Zeloof | L1 |")
L("h-eater", "f-video", "One of the technical builders checked", "S5", "| **B. Ben Eater**")
L("h-musa", "f-video", "One of the technical builders checked", "S5", "| **B. Aaed Musa** (robots)")
L("h-sanderson", "f-video", "Teaches maths by video", "S2", "| **Grant Sanderson**")
L("h-consul", "p-prosperity", "Won it on a third try", "S3", "| **Anant Consul** won Prosperity 3 on a third try")
L("h-consul", "c-imc", "Became an intern", "S3", "passed it and became an intern")
L("h-fenner", "c-zed", "Contributor, then intern, then staff", "S4", "Bennet Fenner found Zed in 2023")
L("h-fenner", "p-opensource", "Hired after contributing", "S4", "Bennet Fenner found Zed in 2023")
L("h-pushkarev", "p-opensource", "The cost: heavy use, little pay", "S4", "Denis Pushkarev left a well-paid job to maintain core-js")
L("h-cairo", "p-papers", "A posted result opened a PhD place", "S4", "posted it in February 2025 and began a PhD at Maryland")
L("h-henkel", "p-kaggle", "Former number 1", "S2", "| **Christof Henkel**")
L("h-henkel", "c-nvidia", "On its Kaggle team", "S2", "now on NVIDIA's Kaggle team")
L("h-xu", "p-kaggle", "Former number 1", "S2", "| **Guanshuo Xu**")
L("h-xu", "c-h2o", "Worked there", "S2", "PhD topic matched a contest later won | Contest results; worked at H2O.ai")
L("h-singer", "p-kaggle", "Former number 1", "S2", "| **Philipp Singer**")
L("h-singer", "c-h2o", "Worked there", "S2", "Research training | Contest results; worked at H2O.ai")
L("h-korotkevich", "p-codeforces", "Among the highest ratings ever", "LIV", "Two accounts have ever reached 4000: jiangly (4039) and tourist (4009)")
L("h-qi", "p-codeforces", "Picked from its all-time ranking", "S2", "Names the rules produced (fixed before reading stories): 1 tourist, jiangly, Benq")
L("h-lopez", "p-bounty", "One of the first to earn $1 million in rewards", "S2", "HackerOne, first people to earn $1 million in bug rewards")
L("h-wildeford", "p-acx", "Won the contest on the fourth try", "S2", "Placed 20th, 12th, 12th, then 1st in four contests")
L("h-norvig", "f-proof", "A claim about contest winners, later withdrawn", "SKL", "Peter Norvig of Google said this, then withdrew it")
L("h-kolar", "s-power-elec", "Known for a power converter", "S2", "| **Johann Kolar**")
L("h-peng", "s-power-elec", "Listed under power engineering; the report counts this group's work as converters", "S2", "Something other people used (PyTorch, vLLM, LLVM, converters)")
for h in ["h-kwon", "h-lattner", "h-henkel", "h-kolar", "h-lopez"]:
    L(h, "g-survivor", "Picked from a list of winners", "S2", "People are picked by rule from a list that an outsider keeps")

# ---------------------------------------------------------------- trends: 49 findings, rows parsed from the trends report by build.py
AREAS = {"A": ("f-computing", "Computing and security"), "B": ("f-health", "Health"), "C": ("f-energy", "Energy and materials"), "D": ("f-money", "Money and policy"),
         "E": ("f-consumer", "Consumer goods"), "F": ("f-media", "Media, games and education"), "G": ("f-spacerobots", "Space, robots and transport"), "H": ("f-science", "Science and society"), "X": ("f-science", None)}
AREA_NOTE = {"A": "Software, AI, security, chips, quantum and telecoms: six early signals searched and attacked.", "B": "Six early signals in health.", "C": "Six early signals in energy and materials.", "D": "Six early signals in money, law and policy.",
             "E": "Six early signals in things people buy.", "F": "Six early signals in media, games and education.", "G": "Six early signals in space, robots and transport.", "H": "Six early signals in science and society, plus one from my own data."}
TREND_TITLE = {"A1": "Cable with air in the middle", "A2": "Phone masts as drone radar", "A3": "Common digital keys expire", "A4": "Software waits to update", "A5": "Open source shuts its door", "A6": "Proof used on real software",
               "B1": "Lab monkey prices in China", "B2": "China's cell and gene route", "B3": "Drug-resistant ringworm", "B4": "Animal sedative in fentanyl", "B5": "Cancer isotope goes private", "B6": "Morning-after antibiotic limits",
               "C1": "Africa buys Chinese batteries", "C2": "India leaves bottled gas", "C3": "TFA, a forever chemical", "C4": "Grid-forming batteries", "C5": "Factory-size heat storage", "C6": "Acid from fertiliser waste",
               "D1": "Borrowing in China", "D2": "Shops must take cash", "D3": "Platforms pay for scams", "D4": "EU keeps its scrap", "D5": "Insurers leave out AI errors", "D6": "Injury cover for app drivers",
               "E1": "Korean skincare in the EU", "E2": "Gulf perfume in Europe", "E3": "Clothes that cool you", "E4": "Old clothes lose value", "E5": "Natural food colours", "E6": "Chinese ice cream in Europe",
               "F1": "Exams leave the home", "F2": "Age as a phone setting", "F3": "UK degrees taken abroad", "F4": "Ticket resale price caps", "F5": "India pays for phone soaps", "F6": "Games with no install",
               "G1": "Small national satellites", "G2": "Battery cargo ships", "G3": "Ethanol as ship fuel", "G4": "Too many robot screws planned", "G5": "Driverless delivery vans", "G6": "Engineer adverts beat the rest",
               "H1": "Funders refuse publishing fees", "H2": "Shorter legal working week", "H3": "School closures in Latin America", "H4": "Gene-silencing pest sprays", "H5": "Retractions cost universities", "H6": "Mirror life barred", "X1": "Flood of home-made theories"}
# one line of plain background where the table row alone is too short (words from the finding itself)
GRADE_C = {"A2": ("No paying buyer was found.", "Phone masts as drone radar (A2: no paying buyer)"), "C6": ("There are plans, not plants.", "Acid from fertiliser waste in China (C6: plans, not plants)"), "F6": ("In China they already take a fifth of the market.", "Games with no install (F6: not early in China)"),
           "H3": ("Falling births now show up as school closures. Watch, do not rely on.", "School closures in Latin America (H3)"), "E2": ("It took a quarter of EU outside imports and is no longer rising.", "Gulf perfume in Europe (E2: no longer rising)"), "E6": ("It looks like a fad.", "Chinese ice cream in Europe (E6: looks like a fad)")}
PT = "The report marks this as its own reading, a guess, not a finding."
sg("x-gatekeeper", "Pattern: rules move to gatekeepers", "G", "Age checks go to phone makers, scam costs to platforms, ticket limits to resale sites. The gatekeeper is easier to fine.", PT, [("TRD", "**Rules are moving from the seller to the gatekeeper.**")])
sg("x-trust", "Pattern: trust rebuilt with delay", "G", "Software waits a day, projects admit only known people, exams go back to centres. Cheap AI cheating and junk is one cause, shown in some cases only.", PT, [("TRD", "**Trust is being rebuilt by adding delay, people or a test room.**")])
sg("x-backup", "Pattern: backup is valued again", "G", "Cash, own satellites, steady grids, scrap metal, and a second currency to borrow in. War and sanctions are behind part of this.", PT, [("TRD", "**Backup is valued again.**")])
sg("x-china", "Pattern: China uses it first", "G", "Driverless vans, river ships, heat storage, injury cover. Chinese sources were mostly seen as summaries, so errors are most likely here.", PT, [("TRD", "**China is often the largest early user.**")])
sg("x-plans", "Pattern: plans run ahead of use", "G", "Robot screws, acid plants, grid batteries. An earlier base rate fits: most power projects that ask for a grid connection are never built.", PT, [("TRD", "**Plans run ahead of use.**")])
for x, q, ts in [("x-gatekeeper", "Age checks go to phone makers, scam costs to platforms, ticket limits to resale sites", ["F2", "D3", "F4"]),
                 ("x-trust", "Software waits a day, projects admit only known people, exams go back to centres", ["A4", "A5", "F1"]),
                 ("x-backup", "Cash, own satellites, steady grids, scrap metal, and a second currency to borrow in", ["D2", "G1", "C4", "D4", "D1"]),
                 ("x-china", "Driverless vans, river ships, heat storage, injury cover", ["G5", "G2", "C5", "D6"]),
                 ("x-plans", "Robot screws, acid plants, grid batteries", ["G4", "C6", "C4"])]:
    for t in ts:
        L("t-" + t, x, "An example of this pattern, in the report's own reading", "TRD", q, True)
L("x-plans", "g-builtnotannounced", "The base rate behind this pattern", "TRD", "An earlier base rate fits: 13%", True)
L("t-C4", "f-grid", "Batteries that hold power grids steady", "TRD", "batteries that hold power grids steady")
L("t-A5", "p-opensource", "Getting in is harder for strangers", "TRD", "| A5 | Free-software projects block strangers' code |")

# ---------------------------------------------------------------- small maps for MAP.md: (title, sentence, ids, direction)
MAPS = [
    ("The five bets", "Bets 1, 3 and 5 share one risk, AI spending. Bets 2 and 4 spread it.", ["f-ai", "bet-chips", "bet-fastai", "bet-specs", "bet-power", "s-motor", "bet-motors"]),
    ("Bet 1: open chips", "What to learn, what to show, who to watch.", ["bet-chips", "s-verilog", "s-formal", "p-test-chip", "p-tinytapeout", "p-opencore", "c-tenstorrent", "c-lowrisc"]),
    ("Bet 2: power electronics", "Predict, build, measure, publish.", ["bet-power", "s-power-elec", "s-measure", "p-test-converter", "p-magnet", "t-C4", "c-amperesand"]),
    ("Bet 3: faster AI", "Best success stories, most crowded.", ["bet-fastai", "s-lowlevel", "p-nanogpt", "h-jordan", "c-openai", "g-aikernels", "c-tenstorrent"]),
    ("Bet 4: robot motors", "The thinnest evidence.", ["bet-motors", "s-motor", "p-motortable", "h-katz", "c-mjbots", "bet-power"]),
    ("Bet 5: right specifications", "Close to being disproved.", ["bet-specs", "s-formal", "g-aiproofs", "g-aispecs", "p-specfix", "c-normal", "t-A6"]),
    ("Getting noticed", "Routes with the best evidence. Nothing is proven to cause success.", ["f-proof", "p-supervised", "p-placement", "p-opensource", "g-topcoauthor", "g-oss12", "g-beginners", "g-survivor"]),
    ("Where AI money reaches", "The first four lean on it heavily, the last two in part. If cloud firms cut spending, the first four fall together.", ["f-ai", "f-chips", "f-photonics", "f-boards", "f-dctrades", "f-grid", "f-storage"]),
    ("Who gets in", "Why defence and space were dropped.", ["g-usperson", "f-defence", "f-space", "c-muon-space", "c-true-anomaly", "c-chaos-industries"]),
    ("Patterns in the trends", "The report's own guesses, so the lines are dotted.", ["x-trust", "t-A4", "t-A5", "t-F1", "x-gatekeeper", "t-F2", "t-D3", "t-F4"]),
    ("What predicts anything", "Most popular signals do not.", ["f-forecast", "g-fastgrowers", "g-yieldcurve", "g-crashwarning", "g-sharepatterns", "g-congress", "g-investboom"]),
]
