"""Builds brain.html, notes/ and MAP.md from data.py, and refuses to if any fact has lost its source.
Run from anywhere:  python3 brain/build/build.py
Checks: every quote is on one line of its report; every web address appears in the reports; every link joins
two real notes; every arrow in MAP.md is a link in the data. It never opens world/."""
import collections, json, os, re, shutil, sys, textwrap
from urllib.parse import urlparse
sys.dont_write_bytecode = True
import data as D

HERE = os.path.dirname(os.path.abspath(__file__))
BRAIN, ROOT = os.path.dirname(HERE), os.path.dirname(os.path.dirname(HERE))
SHA = "4ae2cba065dddebc6a82eefc95dfa4755ff989ea"
REPO = "https://github.com/anshulec23-cloud/edelina/blob/"
KINDS = [("bet", "Bets"), ("field", "Fields"), ("skill", "Skills"), ("company", "Companies"), ("project", "Projects"), ("signal", "Signals"), ("person", "People")]
EV = {"S": "Strong", "M": "Medium", "W": "Weak", "G": "Guess or untested", "X": "Evidence points against", "T": "Topic, not graded"}
TAG = {"S": "strong", "M": "medium", "W": "weak", "G": "guess", "X": "against", "T": "topic"}
errors = []

# ---- the reports, read once
text = {}
for top in ("research", "research2"):
    for d, _, fs in os.walk(os.path.join(ROOT, top)):
        for f in fs:
            if f.endswith((".md", ".txt")):
                p = os.path.join(d, f)
                text[os.path.relpath(p, ROOT)] = open(p, encoding="utf-8").read().split("\n")
MDLINK = re.compile(r"\[([^\[\]]*)\]\((https?://[^()\s]+(?:\([^()\s]*\)[^()\s]*)*)\)")
URLS = {}  # address -> link text used in the reports
for p in sorted(text, key=lambda p: (p.startswith("research2/FINAL"), p)):
    for line in text[p]:
        for label, u in MDLINK.findall(line):
            if len(label) > 3 or u not in URLS:
                URLS[u] = label if len(label) > 3 else URLS.get(u, "")
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
plain = lambda s: re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s).replace("**", "").replace("*", "").strip()


def find(path, quote, who):
    path = D.F.get(path, path)
    for i, line in enumerate(text[path], 1):
        if quote in line:
            return {"p": path, "l": i}
    errors.append(f"{who}: quote not found in {path}: {quote!r}")
    return {"p": path, "l": 1}


def web(part, who):
    hit = sorted((u for u in URLS if part in u), key=len)
    if not hit:
        errors.append(f"{who}: web address not in the reports: {part}")
        return None
    return source(hit[0])


def source(u):
    host = urlparse(u).netloc.replace("www.", "")
    label = plain(URLS.get(u, "")).strip("`")
    return {"u": u, "t": f"{label} ({host})" if label and label.lower() != host else host}


# ---- companies: read from the three tables in the money report
MON = D.F["MON"]
TRUST = {"High": "S", "Medium": "M"}


def section(path, start, stop):
    lines = text[path]
    a = next(i for i, l in enumerate(lines) if l.startswith(start))
    b = next((i for i, l in enumerate(lines) if i > a and l.startswith(stop)), len(lines))
    return lines[a:b]


def company(cells, row, note, trust):
    name = re.search(r"\*\*(.+?)\*\*", cells[0])[1]
    market = plain(cells[1])
    refs = [(MON, row)]
    if name in D.COMPANY_EXTRA:
        note += " " + D.COMPANY_EXTRA[name]
        refs.append(("ATK", "Amperesand, 10 in Singapore") if name == "Amperesand" else ("OUT", D.US_BOARD[name]))
    D.N("c-" + slug(name), "company", name, TRUST[trust], note, f"The money report's trust mark for its pay figures is '{trust}'. It says nothing about your chances.", refs, D.COMPANY_URL.get(name, []))
    if D.COMPANY_FIELD[name]:
        D.L("c-" + slug(name), D.COMPANY_FIELD[name], f"Its market in the report: {market[0].lower() + market[1:]}", MON, row)
    if name in D.US_BOARD and re.search(r"All|Of \d+|14 of", D.COMPANY_EXTRA[name]):
        D.L("c-" + slug(name), "g-usperson", D.COMPANY_EXTRA[name], "OUT", D.US_BOARD[name])


def rows(lines):
    for l in lines:
        if l.startswith("| **"):
            yield [c.strip() for c in l.strip().strip("|").split("|")], l


end = lambda s: (s if s.endswith(".") else s + ".").replace(" [E]", " (an estimate)").replace(" [S]", "").replace(" [F]", "")
for c, row in rows(section(MON, "### A. The average", "### B.")):
    where = plain(c[0].split("**")[-1]).strip(", ")
    company(c, row, f"{where}. Works in {plain(c[1])[0].lower() + plain(c[1])[1:]}. Average pay there is over the report's line, which is twice the national average wage: {end(plain(c[2]))} Watch out: {end(plain(c[4])[0].lower() + plain(c[4])[1:])}", c[3])
for c, row in rows(section(MON, "### B. Most advertised", "### C.")):
    over = plain(c[4])
    company(c, row, f"US firm in {plain(c[1])[0].lower() + plain(c[1])[1:]}. " + (f"{over} priced adverts" if "of" in over else f"{over} of {plain(c[2])} priced adverts") + f" were over $174,000 a year; the middle one paid {plain(c[3])}.", c[5])
for c, row in rows(section(MON, "### C. Certain jobs", "**No trusted firm")):
    company(c, row, f"US jobs in this market: {plain(c[1])[0].lower() + plain(c[1])[1:]}. Jobs seen over the $174,000 line: {end(plain(c[2]))} That does not mean the firm pays everyone this much.", c[3])

# ---- trends: 49 findings, one note each
fnd = {os.path.basename(p)[0]: p for p in text if p.startswith("research2/trends/findings/")}
TRD = D.F["TRD"]
for k, (fid, name) in D.AREAS.items():
    if name:
        head = text[fnd[k]][0]
        D.N(fid, "field", name, "T", D.AREA_NOTE[k], "A topic that groups other notes. It makes no claim, so it has no grade.", [(fnd[k], head)])
grade = {}
for g, a, b in [("S", "### Grade A", "### Grade B"), ("M", "### Grade B", "### Grade C")]:
    for l in section(TRD, a, b):
        m = re.match(r"\| ([A-HX]\d) \| (.+?) \| (.+?) \| (.+?) \|$", l)
        if m:
            grade[m[1]] = (g, l, *[plain(x) for x in m.groups()[1:]])
for t, title in D.TREND_TITLE.items():
    path = fnd[t[0]]
    sec = section(path, f"## {t}.", "## ")
    if t in D.GRADE_C:
        n, q = D.GRADE_C[t]
        g, refs, why = "W", [(TRD, q)], "Graded C by the trends report: watch, do not rely on it."
        note = plain(next(l for l in sec if l.startswith("**Claim.**")).split("**Stage")[0].replace("**Claim.**", "")) + " " + n
    else:
        g, row, what, num, doubt = grade[t]
        refs = [(TRD, row)]
        why = {"S": "Graded A by the trends report: several kinds of evidence, including rules or money already committed. Most pages were seen only as summaries.",
               "M": "Graded B by the trends report: real, with corrections. Most pages were seen only as summaries."}[g]
        note = f"{end(what)} {'Evidence' if g == 'S' else 'Key fact'}: {end(num)} Main doubt: {end(doubt)}"
    refs.append((path, sec[0]))
    D.N("t-" + t, "signal", title, g, note, why, refs, [])
    seen = []
    for l in sec:
        for _, u in MDLINK.findall(l):
            if u not in seen:
                seen.append(u)
    D.NODES[-1]["exact"] = seen[:3]
    D.L("t-" + t, D.AREAS[t[0]][0], f"Finding {t} in this area", path, sec[0])

# ---- check everything and resolve sources
ids = {}
for n in D.NODES:
    if n["id"] in ids:
        errors.append("two notes share the id " + n["id"])
    ids[n["id"]] = n
    n["at"] = [find(f, q, n["id"]) for f, q in n["refs"]]
    n["web"] = [source(u) for u in n.get("exact", [])] + [w for w in (web(u, n["id"]) for u in n["urls"]) if w]
    if not n["refs"]:
        errors.append(n["id"] + " has no source")
pairs = {}
for l in D.LINKS:
    for e in (l["a"], l["b"]):
        if e not in ids:
            errors.append(f"link {l['a']} - {l['b']}: no note called {e}")
    k = frozenset((l["a"], l["b"]))
    if k in pairs:
        errors.append(f"link given twice: {l['a']} - {l['b']}")
    pairs[k] = l
    l["at"] = find(l["file"], l["quote"], f"{l['a']} - {l['b']}")
deg = {i: 0 for i in ids}
for l in D.LINKS:
    for e in (l["a"], l["b"]):
        deg[e] = deg.get(e, 0) + 1
errors += [f"{i} has no links" for i, d in deg.items() if d == 0 and i not in ("c-sanki-engineering", "c-asahi-kogyosha")]
for title, _, mids in D.MAPS:
    errors += [f"map '{title}': no note called {i}" for i in mids if i not in ids]
if errors:
    sys.exit("NOT BUILT\n" + "\n".join(errors))

order = {k: i for i, (k, _) in enumerate(KINDS)}
nodes = sorted(D.NODES, key=lambda n: (order[n["kind"]], n["title"].lower()))
line_url = lambda a: f"{REPO}{SHA}/{a['p']}?plain=1#L{a['l']}"

# ---- brain.html
payload = {"repo": REPO + SHA + "/", "nodes": [{"id": n["id"], "k": n["kind"], "t": n["title"], "e": n["ev"], "n": n["note"], "y": n["why"], "r": n["at"], "w": n["web"]} for n in nodes],
           "links": [{"a": l["a"], "b": l["b"], "y": l["why"], "r": l["at"], **({"g": 1} if l["guess"] else {})} for l in D.LINKS]}
js = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace('{"id"', '\n{"id"').replace('{"a"', '\n{"a"')
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", js).replace("{{NODES}}", str(len(nodes))).replace("{{LINKS}}", str(len(D.LINKS)))
open(os.path.join(BRAIN, "brain.html"), "w", encoding="utf-8").write(html)

# ---- Obsidian notes
out = os.path.join(BRAIN, "notes")
shutil.rmtree(out, ignore_errors=True)
fname = lambda t: re.sub(r'[\\/:*?"<>|#^\[\]]', "", t.replace(": ", " - ").replace("'", "")).strip()
names = {}
for n in nodes:
    f = fname(n["title"])
    assert f.lower() not in names, f
    names[f.lower()] = n["id"]
wiki = lambda i: f"[[{fname(ids[i]['title'])}]]" if fname(ids[i]["title"]) == ids[i]["title"] else f"[[{fname(ids[i]['title'])}|{ids[i]['title']}]]"
for n in nodes:
    d = os.path.join(out, dict(KINDS)[n["kind"]])
    os.makedirs(d, exist_ok=True)
    mine = sorted(((l, l["b"] if l["a"] == n["id"] else l["a"]) for l in D.LINKS if n["id"] in (l["a"], l["b"])), key=lambda x: (order[ids[x[1]]["kind"]], ids[x[1]]["title"]))
    s = ["---", f"kind: {n['kind']}", f"evidence: {TAG[n['ev']]}", f"tags: [{n['kind']}, evidence/{TAG[n['ev']]}]", "---", "", f"# {n['title']}", "", n["note"], "", f"**Evidence: {EV[n['ev']]}.** {n['why']}", ""]
    if mine:
        s += ["## Links", ""] + [f"- {wiki(o)}: {'(guess) ' if l['guess'] else ''}{l['why']} ([source]({line_url(l['at'])}))" for l, o in mine] + [""]
    s += ["## Sources", ""] + [f"- [{a['p']}, line {a['l']}]({line_url(a)})" for a in n["at"]] + [f"- [{w['t']}]({w['u']}), cited by the report" for w in n["web"]]
    open(os.path.join(d, fname(n["title"]) + ".md"), "w", encoding="utf-8").write("\n".join(s) + "\n")
s = ["# Home", "", f"{len(nodes)} notes and {len(D.LINKS)} links, made from `research/` and `research2/` on 2 January 2027.", "", "Your plan puts market research after the profile report due at the end of week 6: 14 February 2027, or 21 February if week 1 starts on 11 January. Reading this sooner breaks that order.", "", "Start with [[Bet 1 - Open chips, really made|Bet 1]] and [[Bet 2 - Power electronics, measured|Bet 2]].", "",
     "**Evidence:** strong, medium, weak, guess or untested, points against, or topic (not graded). Each note says why. Search `tag:#evidence/strong` to filter.", ""]
for k, label in KINDS:
    s += [f"## {label}", ""] + [f"- {wiki(n['id'])} ({EV[n['ev']].lower()})" for n in nodes if n["kind"] == k] + [""]
open(os.path.join(out, "Home.md"), "w", encoding="utf-8").write("\n".join(s))

# ---- MAP.md
SHAPE = {"bet": ('(["', '"])'), "field": ('("', '")'), "skill": ('["', '"]'), "company": ('[["', '"]]'), "project": ('["', '"]'), "signal": ('["', '"]'), "person": ('(["', '"])')}
STYLE = ["classDef strong fill:#0e3d7e,stroke:#0e3d7e,color:#fff", "classDef medium fill:#1b64be,stroke:#1b64be,color:#fff", "classDef weak fill:#cce3fd,stroke:#2370cd,color:#111",
         "classDef guess fill:#fff,stroke:#666,color:#111,stroke-dasharray:4 3", "classDef against fill:#b3282a,stroke:#b3282a,color:#fff", "classDef topic fill:#e4e4e4,stroke:#777,color:#111"]
s = ["# Map", "", "Small pictures of the second brain, for reading on a phone. Made from `research/` and `research2/` on 2 January 2027. Every line is a link in the data, with a source in `brain.html` and in `notes/`.", "",
     "Your plan puts market research after the profile report due at the end of week 6: 14 February 2027, or 21 February if week 1 starts on 11 January. Reading this sooner breaks that order.", "",
     "**Colour shows evidence:** dark blue is strong, mid blue is medium, pale blue is weak, white with a dashed edge is a guess or untested, red means evidence points against, grey is a topic. A dotted line is a guess.", ""]
for title, sub, mids in D.MAPS:
    s += [f"## {title}", "", sub, "", "```mermaid", '%%{init: {"flowchart": {"nodeSpacing": 14, "rankSpacing": 26, "padding": 7}}}%%', "flowchart LR"]
    for i in mids:
        a, b = SHAPE[ids[i]["kind"]]
        s.append(f"  {i.replace('-', '_')}{a}{'<br>'.join(textwrap.wrap(ids[i]['title'], 15, break_long_words=False))}{b}:::{TAG[ids[i]['ev']]}")
    used = set()
    for l in D.LINKS:
        if l["a"] in mids and l["b"] in mids:
            a, b = (l["a"], l["b"]) if mids.index(l["a"]) < mids.index(l["b"]) else (l["b"], l["a"])
            s.append(f"  {a.replace('-', '_')} {'-.-' if l['guess'] else '---'} {b.replace('-', '_')}")
            used |= {a, b}
    assert used == set(mids), (title, set(mids) - used)
    s += ["  " + x for x in STYLE if x.split()[1] in {TAG[ids[i]["ev"]] for i in mids}] + ["```", ""]
open(os.path.join(BRAIN, "MAP.md"), "w", encoding="utf-8").write("\n".join(s))
print(len(nodes), "notes,", len(D.LINKS), "links,", sum(len(n["web"]) for n in nodes), "web sources")
print(dict(collections.Counter(n["kind"] for n in nodes)), dict(collections.Counter(n["ev"] for n in nodes)))
