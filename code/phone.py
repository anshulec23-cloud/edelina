"""Phone logging (PLAN.md section 13). The subject replies to GitHub messages; this program keeps the logs.

    python code/phone.py run                 what .github/workflows/phone.yml calls. Needs PHONE_KEY and GITHUB_TOKEN
    python code/phone.py tests               for the question chat: write, check, seal and post every missing H1 test
    python code/phone.py guess               for the guess chat: guess, seal and post every score that can be guessed now
    python code/phone.py seal FILE.json      for AI chats: check a file, print one sealed line for the mailbox

Every run reads all new messages in order, so a missed or cancelled run loses nothing. It never reads world/.
"""
import argparse, base64, copy, csv, io, json, os, re, secrets, subprocess, sys, tempfile, urllib.request, zlib
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import scoring as s

SLOTS = (3, 3, 3, 3, 2, 2, 0)                # H1 tests per day, Monday to Sunday: 16 a week
CUTOFF = datetime(2027, 1, 3, 21, tzinfo=s.KUWAIT)
EVENING = 19                                 # from this hour, ask for the day's numbers
HOURS_LIMIT, LONGEST = 10, 90                # weekly limit; a test left open longer counts as this many minutes
HELP = ("I did not understand that. You can reply:\n- `start` for the next test\n- letters, such as `ABDCA BDCAA 4` (the last number is your focus, 1 to 5)\n"
        "- `later` to leave a test you have not started\n- three numbers, such as `7.5 3 0`: hours of sleep, study and work\n"
        "- `done 1A 15` after 15 minutes of study on topic 1A")
PRACTICE = [("What is 2 + 3?", "5", "4", "6", "23"), ("Which is a colour?", "Blue", "Seven", "Table", "Run"),
            ("How many days are in a week?", "7", "5", "10", "12"), ("Which one is an animal?", "Cat", "Chair", "Rain", "Monday"),
            ("What is 10 - 4?", "6", "5", "7", "14"), ("Which is the largest?", "100", "10", "1", "50"),
            ("What comes after B?", "C", "A", "D", "Z"), ("Which is a fruit?", "Apple", "Stone", "Shoe", "Cloud"),
            ("How many legs has a dog?", "4", "2", "6", "8"), ("What is half of 8?", "4", "2", "6", "16")]


# ---------- sealing ----------

def private_key(password):
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
    from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if len(password) < 16:
        raise SystemExit("PHONE_KEY must be at least 16 characters long")
    return X25519PrivateKey.from_private_bytes(Scrypt(salt=b"blank-canvas-phone", length=32, n=2 ** 14, r=8, p=1).derive(password.encode()))


def public_text(key):
    return base64.b64encode(key.public_key().public_bytes_raw()).decode()


def _cipher(shared, one, two):
    from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
    from cryptography.hazmat.primitives.hashes import SHA256
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return ChaCha20Poly1305(HKDF(SHA256(), 32, None, b"phone" + one + two).derive(shared))


def seal(data, public):
    """Anyone with the public key can seal. Only PHONE_KEY opens it."""
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
    theirs, mine = base64.b64decode(public), X25519PrivateKey.generate()
    ours = mine.public_key().public_bytes_raw()
    box = _cipher(mine.exchange(X25519PublicKey.from_public_bytes(theirs)), ours, theirs)
    return "sealed:" + base64.b64encode(ours + box.encrypt(bytes(12), zlib.compress(json.dumps(data).encode(), 9), None)).decode()


def unseal(text, key):
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PublicKey
    try:
        raw = base64.b64decode(text.removeprefix("sealed:"), validate=True)
        box = _cipher(key.exchange(X25519PublicKey.from_public_bytes(raw[:32])), raw[:32], key.public_key().public_bytes_raw())
        return json.loads(zlib.decompress(box.decrypt(bytes(12), raw[32:], None)))
    except (InvalidTag, ValueError, zlib.error):
        raise ValueError("a sealed line could not be opened; seal it again with the current phone/public.key")


# ---------- what AI chats send ----------

def check_questions(questions, number):
    if len(questions) != number:
        raise ValueError(f"a test needs {number} questions, not {len(questions)}")
    for q in questions:
        if not q["q"].strip() or len(q["options"]) != 4 or len({str(o).strip() for o in q["options"]}) != 4 or q["answer"] not in list("ABCD"):
            raise ValueError("each question needs text, 4 different options and an answer A, B, C or D")
    if len({q["q"].strip() for q in questions}) != number:
        raise ValueError("a question is repeated")


def check(data, skills):
    """Stops on a malformed message. Errors never repeat its contents."""
    kind = data.get("kind")
    if not data.get("model"):
        raise ValueError("the model name is missing")
    if kind == "test":
        if data["skill"] not in skills or data["week"] not in range(1, s.H1_TESTS + 1):
            raise ValueError("unknown skill or week")
        check_questions(data["questions"], s.H1_ITEMS)
    elif kind == "guess":
        if data["skill"] not in skills or data["week"] not in range(2, s.H1_TESTS + 1) or not 0 <= float(data["predicted"]) <= 1:
            raise ValueError("a guess needs a known skill, a week from 2 to 6 and a proportion from 0 to 1")
    elif kind == "pair":
        if data["pair"] not in range(1, s.H2_PAIRS + 1) or len(data["topics"]) != 2 or data["similar_difficulty"] is not True:
            raise ValueError("a pair needs a number, two topics and similar_difficulty true")
        for t in data["tests"]:
            check_questions(t, s.H2_ITEMS)
        if len(data["tests"]) != 2:
            raise ValueError("a pair needs two tests")
    elif kind == "practice":
        if data["side"] not in ("A", "B") or not data["questions"]:
            raise ValueError("saved practice needs side A or B and its questions")
    elif kind == "matches":
        if set(data["left_out"]) != {"A", "B"} or any(n not in range(1, s.H2_ITEMS + 1) for v in data["left_out"].values() for n in v):
            raise ValueError("matches need left_out with question numbers for A and B")
    else:
        raise ValueError("unknown kind of message")
    return data


def shuffled(questions):
    """Options in random order, because a writer may favour one letter."""
    out = []
    for q in questions:
        order = list(range(4))
        secrets.SystemRandom().shuffle(order)
        out.append({"q": q["q"], "options": [q["options"][i] for i in order], "answer": "ABCD"[order.index("ABCD".index(q["answer"]))]})
    return out


def prepare(data, skills):
    check(data, skills)
    if data["kind"] == "test":
        return data | {"questions": shuffled(data["questions"])}
    if data["kind"] == "pair":
        return data | {"tests": [shuffled(t) for t in data["tests"]]}
    return data


# ---------- GitHub ----------

class GitHub:
    def __init__(self, repo, token):
        self.base, self.token = f"https://api.github.com/repos/{repo}", token

    def call(self, method, path, body=None):
        r = urllib.request.Request(self.base + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                   headers={"Authorization": f"Bearer {self.token}", "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(r, timeout=30) as answer:
            return json.load(answer)

    def new_comments(self, since):
        out, page = [], 1
        while True:
            got = self.call("GET", f"/issues/comments?sort=created&direction=asc&per_page=100&page={page}&since={since}")
            out += got
            if len(got) < 100:
                return out
            page += 1

    def open_issues(self):
        return [i for i in self.call("GET", "/issues?state=open&per_page=100") if "pull_request" not in i]

    def open_issue(self, title, body, owner):
        return self.call("POST", "/issues", {"title": title, "body": body, "assignees": [owner]})["number"]

    def say(self, number, body):
        self.call("POST", f"/issues/{number}/comments", {"body": body})

    def close(self, number):
        self.call("PATCH", f"/issues/{number}", {"state": "closed"})


# ---------- the program ----------

def test_id(skill, week):
    return f"h1-w{week}-" + re.sub(r"[^a-z]+", "-", skill.lower()).strip("-")


def show(questions):
    lines = []
    for i, q in enumerate(questions, 1):
        lines.append(f"**{i}.** {q['q']}\n" + "\n".join(f"- {a}) {o}" for a, o in zip("ABCD", q["options"])))
    return "\n\n".join(lines).replace("@", "@\u200b")          # so that code such as @property notifies nobody


class Phone:
    FILES = {"tests.csv", "daily.csv", "profile_sessions.csv", "h2_assignments.csv", "h2_results.csv"}

    def __init__(self, root, hub, key, owner, now, save=lambda message: None):
        self.root, self.hub, self.key, self.owner, self.now, self.save = Path(root), hub, key, owner, now, save
        self.file = self.root / "phone" / "state.json"
        self.state = json.loads(self.file.read_text()) if self.file.exists() else {
            "last_comment": 0, "since": "2027-01-01T00:00:00Z", "mailbox": None, "day": None, "days": {}, "practice": None, "works": None, "tests": {},
            "guesses": {}, "active": None, "pairs": {}, "minutes": {}, "asked": "", "revealed": False, "outbox": []}
        self.skills = s.read_skills(self.root / "human-model" / "ledger.md")
        self.rows, self.here = [], None                      # here: the message thread being answered

    # dates
    @property
    def start(self):
        return s.start_date(self.root)

    @property
    def today(self):
        return self.now.astimezone(s.KUWAIT).date()

    def planned(self, skill, week):
        place, day = self.skills.index(skill), 0
        while place >= SLOTS[day]:
            place, day = place - SLOTS[day], day + 1
        return self.start.date() + timedelta(weeks=week - 1, days=day)

    # output
    def say(self, text, to="day"):
        self.state["outbox"].append([self.here if to == "day" and self.here else to, text])

    def add(self, name, **cells):
        """Queue one new row. Existing rows are never touched."""
        self.rows.append((name, cells))

    def read(self, name):
        path = self.root / "human-model" / "raw" / name
        old = s.read_csv(path) if path.exists() else []
        return old + [c for n, c in self.rows if n == name]

    def write(self):
        raw = self.root / "human-model" / "raw"
        raw.mkdir(parents=True, exist_ok=True)
        for name in sorted({n for n, _ in self.rows}):
            path, header = raw / name, (self.root / "protocol" / "templates" / name).read_text().strip()
            text = path.read_text(encoding="utf-8") if path.exists() else header + "\n"
            count, out = text.count("\n"), io.StringIO()
            writer = csv.DictWriter(out, header.split(","), restval="", lineterminator="\n")
            for n, cells in self.rows:
                if n == name:
                    writer.writerow({"entry_id": f"{path.stem}-{count}"} | cells)
                    count += 1
            path.write_text(text + ("" if text.endswith("\n") else "\n") + out.getvalue(), encoding="utf-8")
        self.rows = []
        self.file.parent.mkdir(exist_ok=True)
        self.file.write_text(json.dumps(self.state, indent=1) + "\n")
        (self.file.parent / "WANTED.md").write_text(self.wanted())

    def finish(self):
        """Save first, then send, then save again. A crash in between repeats a message but never loses a record."""
        self.write()
        self.save("Phone log")
        if self.state["outbox"]:
            for to, text in self.state["outbox"]:
                if to == "open":
                    title, body = text
                    same = [i["number"] for i in self.hub.open_issues() if i["title"] == title]
                    number = same[0] if same else self.hub.open_issue(title, body, self.owner)
                    if title.startswith("Mailbox"):
                        self.state["mailbox"] = number
                    else:
                        old, self.state["day"] = self.state["day"], {"number": number, "date": str(self.today)}
                        self.state["days"][str(number)] = str(self.today)
                        if old and old["number"] != number:
                            self.hub.close(old["number"])
                else:
                    number = self.state["mailbox"] if to == "mailbox" else self.state["day"]["number"] if to == "day" else to
                    self.hub.say(number, text)
            self.state["outbox"] = []
            self.write()
            self.save("Phone log: messages sent")

    # H1
    def marks(self):
        return {r["test_id"]: s.when(r["tested_at"]) for r in self.read("tests.csv")}

    def ready(self):
        """H1 tests that may start now, oldest first, and those waiting for a file from an AI chat."""
        done, go, waiting = self.marks(), [], []
        if not self.start <= self.now <= self.start + timedelta(weeks=8, seconds=-1):
            return [], []
        for week in range(1, s.H1_TESTS + 1):
            for skill in self.skills:
                tid = test_id(skill, week)
                if tid in done or self.planned(skill, week) > self.today:
                    continue
                if week > 1 and test_id(skill, week - 1) not in done:
                    continue                                    # the earlier one comes first
                (go if tid in self.state["tests"] and (week == 1 or tid in self.state["guesses"]) else waiting).append((self.planned(skill, week), week, skill))
        return [(w, k) for _, w, k in sorted(go)], [(w, k) for _, w, k in sorted(waiting)]

    def start_test(self, at):
        st = self.state
        if st["active"]:
            return self.say("You already have a test open. Send your letters, for example `ABDCA BDCAA 4`.")
        if st["practice"] and not st["practice"]["done"]:
            st["active"] = {"id": "practice", "name": "Practice", "at": at, "items": 10}
            return self.say("**Practice test** (does not count)\n\n" + show(unseal(st["practice"]["test"], self.key)["questions"]) + "\n\nReply with 10 letters and your focus.")
        for n, p in st["pairs"].items():
            for side in "AB":
                if side not in p["answers"] and p["due"].get(side) and p["due"][side] <= str(self.today):
                    st["active"] = {"id": f"{n}{side}", "name": p["topics"]["AB".index(side)], "at": at, "items": s.H2_ITEMS}
                    return self.say(f"**Test {n}{side}: {st['active']['name']}**\n\n" + show(unseal(p["sealed"], self.key)["tests"]["AB".index(side)])
                                    + "\n\nAnswer without AI. Reply with 30 letters.")
        go, waiting = self.ready()
        if not go:
            return self.say("No test is ready now." + (f" {len(waiting)} are waiting for an AI chat (`phone/WANTED.md`)." if waiting else ""))
        week, skill = go[0]
        tid = test_id(skill, week)
        st["active"] = {"id": tid, "name": skill, "week": week, "at": at, "items": s.H1_ITEMS}
        st["tests"][tid]["sent_at"] = self.now.isoformat()
        self.say(f"**{skill}, week {week}**\n\n" + show(unseal(st["tests"][tid]["sealed"], self.key)["questions"])
                 + "\n\nAnswer without AI. Reply with 10 letters and your focus from 1 to 5, such as `ABDCA BDCAA 4`.")

    def answer(self, letters, focus, at):
        st, a = self.state, self.state["active"]
        if not a:
            return self.say("No test is open. Reply `start` first.")
        if len(letters) != a["items"]:
            return self.say(f"I count {len(letters)} letters, but this test has {a['items']} questions. Use `-` for one you skip, and send them all again.")
        if a["items"] == 10 and not focus:
            return self.say("Please send the letters again with your focus at the end, 1 to 5: `ABDCA BDCAA 4`.")
        began, ended = s.when(a["at"]), s.when(at)
        minutes = min(max(round((ended - began).total_seconds() / 60), 1), LONGEST)
        st["active"] = None
        if a["id"] == "practice":
            key = "".join(q["answer"] for q in unseal(st["practice"]["test"], self.key)["questions"])
            st["practice"]["done"] = at
            return self.say(f"**Practice finished.** I read `{letters}`, focus {focus}, and marked it {sum(x == y for x, y in zip(key, letters))} of 10. "
                            "It took the time from GitHub, and nothing was added to your real logs.\n\nNow try the evening message: reply `7.5 3 0`.")
        self.count_minutes(ended, minutes)
        if a["items"] == s.H2_ITEMS:
            pair = st["pairs"][a["id"][:-1]]
            pair["answers"][a["id"][-1]] = {"letters": letters, "at": at}
            both = len(pair["answers"]) == 2
            return self.say("Saved. You see no mark until both topics are compared and marked." + (" A checking chat is next." if both else ""))
        questions = unseal(st["tests"][a["id"]]["sealed"], self.key)["questions"]
        right = sum(x == q["answer"] for x, q in zip(letters, questions))
        self.add("tests.csv", corrects="", test_id=a["id"], tested_at=at, skill=a["name"], correct=str(right), total=str(len(questions)), conditions="phone", note="")
        self.add("profile_sessions.csv", corrects="", session_id=a["id"], kind="skill_test", started_at=a["at"], planned_minutes="15",
                 actual_minutes=str(minutes), focus=focus, stretch_minutes="", stretch_solved="", note="")
        go, _ = self.ready()
        self.say(f"Saved: {a['name']}, {right} of {len(questions)}." + (f" Next: **{go[0][1]}**. Reply `start`, or stop here." if go else " That is all for now."))
        self.reveal()

    def reveal(self):
        """After the last H1 test, or the deadline, open the guesses and copy them to the ledger in the order they came."""
        st, over = self.state, self.now > self.start + timedelta(weeks=8, seconds=-1)
        if st["revealed"] or not st["guesses"] or not (over or len(self.marks()) == len(self.skills) * s.H1_TESTS):
            return
        rows = ""
        for tid, g in sorted(st["guesses"].items(), key=lambda x: (s.when(x[1]["at"]), x[1]["order"])):
            d = unseal(g["sealed"], self.key)
            rows += f"| {g['at']} | {tid} | {d['skill']} | {d['predicted']} | {d['model'].replace('|', '/')} |\n"
        ledger = self.root / "human-model" / "ledger.md"
        head, rest = ledger.read_text(encoding="utf-8").split("## H2 study plans", 1)
        ledger.write_text(head.rstrip("\n") + "\n" + rows + "\n## H2 study plans" + rest, encoding="utf-8")
        st["revealed"] = True
        self.say("H1 testing is over. The guesses are now open in `human-model/ledger.md`.")

    # H2
    def study(self, name, minutes, at):
        m = re.fullmatch(r"(\d+)([AB])", name)
        pair = self.state["pairs"].get(m[1]) if m else None
        if not pair or not pair["coin"]:
            return self.say(f"I do not know topic {name}.")
        side, done = m[2], pair["studied"].setdefault(m[2], [])
        total = sum(x[1] for x in done) + minutes
        if pair["due"].get(side) or not 0 < minutes <= s.H2_MINUTES or total > s.H2_MINUTES:
            return self.say(f"Not saved. {name} gets 45 minutes in total, and has {sum(x[1] for x in done)}.")
        previous = s.when(done[-1][0] if done else pair["assigned_at"])
        if (s.when(at) - previous) / timedelta(minutes=1) < minutes - 1:
            return self.say(f"Not saved. Less than {minutes} minutes have passed since the last message about {name}.")
        done.append([at, minutes])
        self.count_minutes(s.when(at), minutes)
        if total < s.H2_MINUTES:
            return self.say(f"Saved. {name}: {total} of 45 minutes.")
        due = s.when(at).astimezone(s.KUWAIT).date() + timedelta(days=s.H2_DELAY_DAYS)
        pair["due"][side] = str(due)
        fixed = "B" if pair["coin"] == "heads" else "A"
        early = side == fixed and (s.when(at).astimezone(s.KUWAIT).date() - s.when(pair["assigned_at"]).astimezone(s.KUWAIT).date()).days < s.H2_FIXED_DAYS
        self.say(f"Saved. {name} is finished. Its test is on {due}." + (" The fixed method ended too early, so this pair can only count as zero or less." if early else ""))

    def flip(self):
        """Two coins a week in weeks 9 to 23, and only when both tests are already here."""
        week = (self.now - self.start) // timedelta(weeks=1) + 1
        flipped = sum(bool(p["coin"]) for p in self.state["pairs"].values())
        while flipped < min(2 * (week - 8), s.H2_PAIRS) and str(flipped + 1) in self.state["pairs"]:
            n = str(flipped + 1)
            p = self.state["pairs"][n]
            p["coin"], p["assigned_at"] = secrets.choice(("heads", "tails")), self.now.isoformat()
            self.add("h2_assignments.csv", corrects="", pair_id=n, assigned_at=p["assigned_at"], topic_1=p["topics"][0], topic_2=p["topics"][1],
                     coin=p["coin"], tests_written_at=p["at"], test_writer_model=p["model"], note="")
            ai, fixed = ("A", "B") if p["coin"] == "heads" else ("B", "A")
            day = lambda d: str(self.today + timedelta(days=d))
            self.say(f"**Pair {n}.** The coin is flipped.\n- {n}{ai}, {p['topics']['AB'.index(ai)]}: **AI coach**, 45 minutes\n- {n}{fixed}, {p['topics']['AB'.index(fixed)]}: "
                     f"**fixed method**, 15 minutes on {day(0)}, {day(2)} and {day(4)}\n\nAfter each session reply, for example, `done {n}{fixed} 15`.")
            flipped += 1

    def mark_pair(self, n, left_out):
        p = self.state["pairs"][n]
        tests = unseal(p["sealed"], self.key)["tests"]
        for side in "AB":
            keep = [i for i in range(s.H2_ITEMS) if i + 1 not in left_out[side]]
            got = p["answers"][side]
            right = sum(got["letters"][i] == tests["AB".index(side)][i]["answer"] for i in keep)
            self.add("h2_results.csv", corrects="", pair_id=n, topic=p["topics"]["AB".index(side)], study_minutes=str(sum(x[1] for x in p["studied"][side])),
                     study_ended_at=p["studied"][side][-1][0], tested_at=got["at"], correct=str(right), total=str(len(keep)), grader_model="phone.py",
                     note=f"{s.H2_ITEMS - len(keep)} practised questions left out")
        p["marked"] = self.now.isoformat()
        self.say(f"Pair {n} is marked. The marks are in `human-model/raw/h2_results.csv`.")

    # messages
    def count_minutes(self, at, minutes):
        week = str((at - self.start) // timedelta(weeks=1) + 1)
        before = self.state["minutes"].get(week, 0)
        self.state["minutes"][week] = before + minutes
        if before < HOURS_LIMIT * 54 <= before + minutes:
            self.say("You have used 9 of your 10 hours this week, counting only tests and study logged here.")

    def mail(self, body, at, order):
        """One or more sealed lines from an AI chat."""
        lines = re.findall(r"^sealed:\S+", body, re.M)
        if not lines:
            return
        st, results = self.state, []
        for line in lines:
            try:
                results.append(self.accept(line, check(unseal(line, self.key), self.skills), at, order))
            except (ValueError, KeyError, TypeError, AttributeError) as e:
                results.append(f"refused: {e}" if isinstance(e, ValueError) else "refused: a field is missing or has the wrong form")
            order += 1
        self.say("\n".join(f"- {r}" for r in results), "mailbox")

    def accept(self, line, d, at, order):
        st, kind = self.state, d["kind"]
        if kind in ("test", "guess"):
            tid = test_id(d["skill"], d["week"])
            box = st["tests"] if kind == "test" else st["guesses"]
            if tid in box:
                raise ValueError(f"{tid} already has a {kind}; the first one stands")
            if kind == "guess":
                done, before = self.marks(), test_id(d["skill"], d["week"] - 1)
                if tid in done or st["tests"].get(tid, {}).get("sent_at"):
                    raise ValueError(f"{tid} was already sent")
                if before not in done or s.when(at) <= done[before]:
                    raise ValueError(f"{tid} must be guessed after the mark of {before}")
            box[tid] = {"sealed": line, "at": at, "order": order}
            return f"{kind} for {tid} received"
        n = str(d["pair"])
        if kind == "pair":
            if int(n) != len(st["pairs"]) + 1:
                raise ValueError(f"the next pair is number {len(st['pairs']) + 1}")
            plain = lambda t: " ".join(t.casefold().split())
            probes = [r["topic"] for r in s.table(self.root / "human-model" / "ledger.md", "Probe topics")]
            taken = {plain(t) for p in st["pairs"].values() for t in p["topics"]} | {plain(t) for t in self.skills + probes}
            if len({plain(t) for t in d["topics"]}) < 2 or {plain(t) for t in d["topics"]} & taken:
                raise ValueError("a topic is repeated, or is a tested skill or probe topic")
            st["pairs"][n] = {"sealed": line, "at": at, "model": d["model"], "topics": d["topics"], "coin": "", "assigned_at": "",
                              "studied": {}, "due": {}, "answers": {}, "practised": {}, "marked": ""}
            return f"pair {n} received"
        pair = st["pairs"].get(n)
        if not pair or pair["marked"]:
            raise ValueError("no such open pair")
        if kind == "practice":
            if d["side"] in pair["practised"] or d["side"] in pair["answers"]:
                raise ValueError("practice questions must be saved once, before the test")
            pair["practised"][d["side"]] = d["questions"]
            return f"practice questions for {n}{d['side']} saved"
        if len(pair["answers"]) < 2 or len(pair["practised"]) < 2:
            raise ValueError("both tests and both lists of practice questions are needed first")
        self.mark_pair(n, d["left_out"])
        return f"pair {n} marked"

    def reply(self, text, at):
        text = text.replace("\u2014", "--").replace("\u2013", "-").strip(" \n\r\t`.!")     # phones turn -- into a dash
        word = text.lower()
        if word in ("start", "go"):
            return self.start_test(at)
        if word == "later":
            return self.say("You have already seen the questions, so please answer them now. Use `-` for any you skip." if self.state["active"]
                            else "Fine. It stays on the list, and can be made up until the end of week 8.")
        m = re.fullmatch(r"done\s+(\d+[ab])\s+(\d+)", word)
        if m:
            return self.study(m[1].upper(), int(m[2]), at)
        m = re.fullmatch(r"(\d+(?:\.\d+)?)[\s,]+(\d+(?:\.\d+)?)[\s,]+(\d+(?:\.\d+)?)", word)
        if m:
            return self.day_numbers([float(x) for x in m.groups()])
        m = re.fullmatch(r"([a-d\-\s]+?)\s*([1-5])?", word)
        if m:
            return self.answer(re.sub(r"\s", "", m[1]).upper(), m[2] or "", at)
        self.say(HELP)

    def day_numbers(self, numbers):
        if any(x > 24 for x in numbers) or sum(numbers) > 24:
            return self.say("Those hours do not fit in a day. Send sleep, study and work, such as `7.5 3 0`.")
        practice = self.state["practice"]
        if practice and practice["done"] and not practice.get("numbers"):
            practice["numbers"] = True
            return self.say("**Everything works.** You only need these two kinds of reply.")
        if self.now < self.start:
            return self.say("Daily numbers start in week 1.")
        day = self.state["days"][str(self.here)]              # the day of the message, also just after midnight
        old = [r for r in s.current(self.read("daily.csv")) if r["date"] == day]
        text = [f"{x:g}" for x in numbers]
        self.add("daily.csv", corrects=old[0]["entry_id"] if old else "", date=day, sleep_hours=text[0], study_hours=text[1], work_hours=text[2], note="phone")
        self.say(("Corrected" if old else "Saved") + f" for {day}: sleep {text[0]}, study {text[1]}, work {text[2]}.")

    def read_messages(self):
        st = self.state
        for c in sorted(self.hub.new_comments(st["since"]), key=lambda c: c["id"]):
            if c["id"] <= st["last_comment"]:
                continue
            number, at = int(c["issue_url"].rsplit("/", 1)[1]), c["created_at"].replace("Z", "+00:00")
            st["last_comment"], st["since"] = c["id"], c["created_at"]
            mailbox, day = number == st["mailbox"], str(number) in st["days"]
            writers = {self.owner.lower()} | ({"claude[bot]"} if mailbox else set())
            if c["user"]["login"].lower() not in writers or not (mailbox or day):
                continue
            self.here = number if day else None
            before, rows = copy.deepcopy(st), list(self.rows)
            try:
                if c["updated_at"] != c["created_at"]:
                    self.say("That message was edited, so I cannot use it. Please send a new one.", number)
                elif mailbox:
                    self.mail(c["body"], at, c["id"] * 100)
                else:
                    self.reply(c["body"], at)
                self.settle()
                self.write()                                     # one message at a time, so the next one sees its rows
            except Exception as e:                               # one bad message must not block the rest
                self.state = st = before
                self.rows = rows
                print(f"Message {c['id']} failed: {type(e).__name__}", file=sys.stderr)
                self.say("Something went wrong with that message. Nothing was saved from it. Please send it again.", number)
        self.here = None

    def settle(self):
        """PLAN.md section 5: week 1 is on 4 January only if everything works by the cutoff."""
        st, practice = self.state, self.state["practice"]
        week_one = sum(test_id(k, 1) in st["tests"] for k in self.skills)
        if st["works"] or not (practice and practice.get("numbers") and week_one == s.H1_SKILLS):
            return
        st["works"] = self.now.isoformat()
        if self.now <= CUTOFF:
            (self.root / s.START_FILE).write_text(f"{s.PLANNED}\n")
        self.say(f"All is ready. Week 1 starts on **{self.start.date()}**.")

    def missing(self):
        """(skill, week) of each H1 test not yet received, and of each guess that can be made now."""
        st, done = self.state, self.marks()
        tests = [(k, w) for w in range(1, s.H1_TESTS + 1) for k in self.skills if test_id(k, w) not in st["tests"]]
        guesses = [(k, w) for w in range(2, s.H1_TESTS + 1) for k in self.skills
                   if test_id(k, w - 1) in done and not {test_id(k, w)} & (done.keys() | st["guesses"].keys()) and not st["tests"].get(test_id(k, w), {}).get("sent_at")]
        return tests, guesses

    def wanted(self):
        """What AI chats should send next. Holds no question, answer or guess."""
        st = self.state
        tests, guesses = ([test_id(*x) for x in part] for part in self.missing())
        checks = [n for n, p in st["pairs"].items() if len(p["answers"]) == 2 and not p["marked"]]
        lines = [f"# Wanted from AI chats\n\nWritten by `code/phone.py`. Steps: `protocol/phone/AI-STEPS.md`. Mailbox: issue {st['mailbox']}. Week 1: {self.start.date()}.\n"]
        for title, items in (("H1 tests", tests), ("H1 guesses", guesses), ("H2 pairs to compare", checks)):
            lines.append(f"## {title}: {len(items)}\n\n" + ("\n".join(f"- {i}" for i in items) or "None.") + "\n")
        lines.append(f"## H2 pairs received: {len(st['pairs'])} of {s.H2_PAIRS}\n")
        return "\n".join(lines)

    def set_up(self):
        """The first run: store the public key, open the mailbox and send the practice."""
        public = self.root / "phone" / "public.key"
        mine = public_text(self.key)
        if public.exists():
            if public.read_text().strip() != mine:
                raise SystemExit("PHONE_KEY has changed, so nothing stored can be opened. Put the old one back.")
            return
        public.parent.mkdir(exist_ok=True)
        public.write_text(mine + "\n")
        questions = [{"q": q, "options": list(o), "answer": "A"} for q, *o in PRACTICE]
        self.state["practice"] = {"test": seal({"questions": shuffled(questions)}, mine), "done": "", "numbers": False}
        self.say(["Mailbox for AI chats (do not use)", "AI chats leave sealed tests and guesses here. See `protocol/phone/AI-STEPS.md`."], "open")
        self.say(["Practice: reply `start`", f"@{self.owner} This is a practice run with made-up questions.\n\n1. Reply `start`.\n2. Wait up to 2 minutes for the questions."], "open")

    def daily(self):
        st, local = self.state, self.now.astimezone(s.KUWAIT)
        if self.now < self.start or self.now > self.start + timedelta(weeks=52):
            return
        new_day = not st["day"] or st["day"]["date"] != str(self.today)
        if new_day and local.hour >= 5:
            go, waiting = self.ready()
            due = [f"{n}{x}" for n, p in st["pairs"].items() for x in "AB" if p["due"].get(x) and p["due"][x] <= str(self.today) and x not in p["answers"]]
            lines = [f"@{self.owner} Good morning."]
            if st["active"]:
                lines.append(f"- Still open: **{st['active']['name']}**. The questions are in an earlier message. Reply here with your letters.")
            lines += [f"- Study test **{d}** must be taken **today**. Reply `start`." for d in due]
            if go:
                lines.append(f"- {len(go)} short tests are ready: {', '.join(k for _, k in go[:4])}{' and more' if len(go) > 4 else ''}. Reply `start` for the first.")
            if waiting:
                lines.append(f"- {len(waiting)} tests are waiting for an AI chat (`phone/WANTED.md`).")
            lines.append("- Before bed, reply with hours of sleep, study and work, such as `7.5 3 0`.")
            self.say([f"{self.today:%a %d %b}", "\n".join(lines)], "open")
            self.finish()
        if st["day"] and st["day"]["date"] == str(self.today):
            self.flip()
            if local.hour >= EVENING and st["asked"] != str(self.today) and not any(r["date"] == str(self.today) for r in self.read("daily.csv")):
                st["asked"] = str(self.today)
                self.say(f"@{self.owner} Please reply with today's hours of sleep, study and work, such as `7.5 3 0`.")

    def run(self):
        if self.state["outbox"]:                                 # a run stopped halfway: send what was left
            self.finish()
        self.set_up()
        self.finish()
        self.read_messages()
        self.reveal()
        self.finish()
        self.daily()
        self.finish()


def git_save(root):
    """Commit only the files this program owns, and push."""
    def git(*a, check=True):
        return subprocess.run(["git", "-C", str(root), *a], check=check, capture_output=True, text=True)

    def save(message):
        git("add", "--", "phone", "human-model/raw", "human-model/ledger.md", str(s.START_FILE))
        if git("diff", "--cached", "--quiet", check=False).returncode == 0:
            return
        git("commit", "-q", "-m", message)
        for _ in range(4):
            if git("push", "-q", check=False).returncode == 0:
                return
            git("pull", "-q", "--rebase")
        raise SystemExit("could not push the log")
    return save


# ---------- the question chat and the guess chat ----------
# The chat only starts a command. A separate model call with no tools, files or memory does the thinking, and its text is never printed.

def ask(prompt, model):
    """One isolated model call. Returns (parsed JSON, model name). Errors never repeat what the model wrote."""
    with tempfile.TemporaryDirectory() as empty:
        out = subprocess.run(["claude", "-p", "--model", model, "--tools", "", "--safe-mode", "--strict-mcp-config", "--no-session-persistence",
                              "--output-format", "json", "--system-prompt", "You answer with one JSON value and nothing else."],
                             input=prompt, cwd=empty, capture_output=True, text=True, timeout=900)
    try:
        reply = json.loads(out.stdout)
        text = reply["result"]
        names = reply["modelUsage"]
        return json.loads(text[min(i for i in (text.find("["), text.find("{")) if i >= 0):max(text.rfind("]"), text.rfind("}")) + 1]), max(names, key=lambda n: names[n]["outputTokens"])
    except (ValueError, KeyError, TypeError):
        raise ValueError("the model call gave no usable answer") from None


def write_tests(skill, limits, weeks, ask=ask):
    """Tests for one skill. A second model answers every question without the key; a question counts only if both agree."""
    need, good, writer = len(weeks) * s.H1_ITEMS, {}, ""
    for _ in range(4):
        short = need - len(good)
        if short <= 0:
            break
        got, writer = ask(f"""Write {short + max(3, short // 5)} multiple-choice questions on "{skill}" for an engineer who last studied it years ago.
Limits: {limits or "none"}. Stay inside the skill. Four different options, exactly one clearly right, believable wrong ones of similar length. Mixed difficulty, so that this
person would get about 60% right. Each question stands alone, covers a different point, needs no picture and can be done in 90 seconds with pen and paper. Put any table or code
in the question text. Do not mention options by letter. Check each answer.
Give a JSON list: [{{"q": "...", "options": ["...", "...", "...", "..."], "answer": "B"}}]
""" + ("Do not repeat these questions:\n" + "\n".join(good) if good else ""), "opus")
        fresh = []
        for q in got if isinstance(got, list) else []:
            try:
                check_questions([q], 1)
                fresh += shuffled([q])
            except (ValueError, KeyError, TypeError, AttributeError):
                pass
        if not fresh:
            continue
        blind, _ = ask("Answer each question. Use \"?\" if no option or more than one option is right, or if the question is unclear.\nGive a JSON list of "
                       + f"{len(fresh)} strings, each A, B, C, D or ?, in order.\n"
                       + json.dumps([{"n": i, "q": q["q"], "options": dict(zip("ABCD", q["options"]))} for i, q in enumerate(fresh, 1)]), "sonnet")
        if isinstance(blind, list) and len(blind) == len(fresh):
            good |= {q["q"].strip(): q for q, b in zip(fresh, blind) if b == q["answer"]}
    if len(good) < need:
        raise ValueError(f"only {len(good)} of {need} questions passed the check")
    pool = list(good.values())
    secrets.SystemRandom().shuffle(pool)                         # so that no week is harder by design
    return [{"kind": "test", "skill": skill, "week": w, "model": writer, "questions": pool[i * s.H1_ITEMS:(i + 1) * s.H1_ITEMS]} for i, w in enumerate(weeks)]


def make_guesses(wanted, rows, ask=ask):
    """The model sees only skill names, dates and marks."""
    marks = [f"{r['skill']} | {r['tested_at'][:10]} | {r['correct']} of {r['total']}" for r in rows]
    names = [f"{k}, week {w}" for k, w in wanted]
    got, model = ask("One person takes a 10-question multiple-choice test (4 options) in each of 16 skills every week for 6 weeks. All marks so far:\n" + "\n".join(marks)
                     + "\n\nPredict the next mark for each line below, as a proportion from 0 to 1. Aim for the smallest average absolute error. Single marks are noisy, "
                     "so weigh the skill's own marks, the other skills and any improvement over time.\n" + "\n".join(names)
                     + "\n\nGive a JSON object with each line above as a key and the proportion as its value.", "opus")
    return [{"kind": "guess", "skill": k, "week": w, "predicted": round(float(got[n]), 3), "model": model} for (k, w), n in zip(wanted, names)]


def latest(root, folder):
    """Copy only the files a chat command needs from GitHub's default branch. Nothing from profile files or world/."""
    def git(*a):
        return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True)
    if git("fetch", "-q", "origin", "HEAD").returncode:
        sys.exit("Could not reach GitHub.")
    for name in ("phone/state.json", "phone/public.key", "human-model/ledger.md", "human-model/raw/tests.csv", str(s.START_FILE)):
        got = git("show", f"FETCH_HEAD:{name}")
        if got.returncode == 0:
            (Path(folder) / name).parent.mkdir(parents=True, exist_ok=True)
            (Path(folder) / name).write_text(got.stdout, encoding="utf-8")
    repo = "/".join(git("remote", "get-url", "origin").stdout.strip().removesuffix(".git").replace(":", "/").split("/")[-2:])
    return repo


def post(repo, number, lines):
    """Sealed lines only, in comments short enough for GitHub."""
    while lines:
        size, n = 0, 0
        while n < len(lines) and (n == 0 or size + len(lines[n]) < 55000):
            size, n = size + len(lines[n]) + 1, n + 1
        if subprocess.run(["gh", "api", f"repos/{repo}/issues/{number}/comments", "-F", "body=@-"], input="\n".join(lines[:n]), capture_output=True, text=True).returncode:
            sys.exit("GitHub refused the sealed message. Run the command again.")
        lines = lines[n:]


def chat(root, command, trial=False, weeks=None, only=None):
    """Prints counts and skill names, never a question, answer or guess."""
    with tempfile.TemporaryDirectory() as folder:
        repo, folder = latest(root, folder), Path(folder)
        if trial:                                                # a throwaway key, nothing posted
            (folder / "human-model").mkdir(exist_ok=True)
            (folder / "human-model" / "ledger.md").write_text((root / "human-model" / "ledger.md").read_text(encoding="utf-8"), encoding="utf-8")
            (folder / "phone").mkdir(exist_ok=True)
            (folder / "phone" / "public.key").write_text(public_text(private_key(secrets.token_hex(16))))
        elif not (folder / "phone" / "public.key").exists() or not (folder / "phone" / "state.json").exists():
            sys.exit("Phone logging is not running yet. First finish protocol/phone/PHONE-STEPS.md.")
        public, p = (folder / "phone" / "public.key").read_text().strip(), Phone(folder, None, None, "", datetime.now(timezone.utc))
        tests, guesses = p.missing()
        if command == "guess":
            if not guesses:
                return print("No guess is needed now.")
            lines = [seal(prepare(g, p.skills), public) for g in make_guesses(guesses, s.current(p.read("tests.csv")))]
            post(repo, p.state["mailbox"], lines)
            return print(f"{len(lines)} guesses sealed and posted.")
        limits = {r["skill"]: r.get("limits for the test writer", "") for r in s.table(folder / "human-model" / "ledger.md", "Tested skills")}
        todo = {k: [w for x, w in tests if x == k and (not weeks or w in weeks)] for k in p.skills if not only or k in only}
        todo = {k: v for k, v in todo.items() if v}

        def one(skill):
            try:
                lines = [seal(prepare(t, p.skills), public) for t in write_tests(skill, limits[skill], todo[skill])]
                print(f"{skill}: {len(lines)} tests of {s.H1_ITEMS} written, checked and sealed", flush=True)
                return lines
            except (ValueError, KeyError, subprocess.SubprocessError) as e:
                print(f"{skill}: failed ({e if type(e) is ValueError else type(e).__name__})", flush=True)
                return []
        with ThreadPoolExecutor(6) as pool:
            done = list(pool.map(one, todo))
        lines = [x for part in done for x in part]
        if not trial:
            post(repo, p.state["mailbox"], lines)
        print(f"{len(lines)} of {sum(map(len, todo.values()))} tests sealed" + (", then thrown away (trial)." if trial else " and posted."))
        if not all(done):
            sys.exit("Run the same command again for the rest.")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Phone logging (PLAN.md section 13).")
    ap.add_argument("command", choices=("run", "seal", "tests", "guess"))
    ap.add_argument("file", nargs="?", type=Path)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--trial", action="store_true", help="tests: use a throwaway key and post nothing")
    ap.add_argument("--weeks", type=int, nargs="+")
    ap.add_argument("--skills", nargs="+")
    a = ap.parse_args(argv)
    if a.command in ("tests", "guess"):
        return chat(a.root, a.command, a.trial, a.weeks, a.skills)
    if a.command == "seal":
        data = json.loads(a.file.read_text(encoding="utf-8"))
        public, skills = (a.root / "phone" / "public.key").read_text().strip(), s.read_skills(a.root / "human-model" / "ledger.md")
        try:
            for d in data if isinstance(data, list) else [data]:
                print(seal(prepare(d, skills), public))
        except (ValueError, KeyError) as e:
            sys.exit(f"Not sealed: {e}")
        return
    if not os.environ.get("PHONE_KEY"):
        print("PHONE_KEY is not set yet, so there is nothing to do. See protocol/phone/PHONE-STEPS.md.")
        return
    repo = os.environ["GITHUB_REPOSITORY"]
    Phone(a.root, GitHub(repo, os.environ["GITHUB_TOKEN"]), private_key(os.environ["PHONE_KEY"]), repo.split("/")[0],
          datetime.now(timezone.utc), git_save(a.root)).run()


if __name__ == "__main__":
    main()
