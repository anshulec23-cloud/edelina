"""A full practice run of phone logging on made-up data: 24 weeks, a fake GitHub and a fake clock."""
import contextlib, io, json, random, shutil, sys, tempfile, unittest
from unittest import mock
from datetime import datetime, timedelta, timezone
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
sys.path.insert(0, str(CODE))
import phone
import scoring as s

KEY = phone.private_key("made-up password for tests")
PUBLIC = phone.public_text(KEY)


class FakeGitHub:
    def __init__(self):
        self.issues, self.comments, self.sent = {}, [], []

    def post(self, number, body, at, user="Owner", edited=False):
        stamp = at.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.comments.append({"id": len(self.comments) + 1, "issue_url": f"x/issues/{number}", "body": body, "user": {"login": user},
                              "created_at": stamp, "updated_at": "later" if edited else stamp})

    def new_comments(self, since):
        return [c for c in self.comments if c["created_at"] >= since or c["updated_at"] == "later"]

    def open_issues(self):
        return [{"number": n, "title": t} for n, t in self.issues.items()]

    def open_issue(self, title, body, owner):
        number = 100 + len(self.sent)
        self.issues[number] = title
        self.sent.append((number, body))
        return number

    def say(self, number, body):
        self.sent.append((number, body))

    def close(self, number):
        del self.issues[number]


def questions(n, tag=""):
    return [{"q": f"Question {tag}{i}", "options": [f"right{i}", f"b{i}", f"c{i}", f"d{i}"], "answer": "A"} for i in range(n)]


class World:
    """One made-up owner with a repository of their own."""

    def __init__(self, folder):
        self.root, self.hub = Path(folder), FakeGitHub()
        for part in ("protocol/templates", "human-model/raw"):
            (self.root / part).mkdir(parents=True)
        for f in (ROOT / "protocol/templates").glob("*.csv"):
            shutil.copy(f, self.root / "protocol/templates")
        shutil.copy(ROOT / "human-model/ledger.md", self.root / "human-model")
        (self.root / s.START_FILE).write_text(f"{s.FALLBACK}\n")
        self.skills = s.read_skills(self.root / "human-model/ledger.md")
        self.now = datetime(2027, 1, 2, 9, tzinfo=s.KUWAIT)

    def run(self):
        phone.Phone(self.root, self.hub, KEY, "owner", self.now).run()

    @property
    def state(self):
        return json.loads((self.root / "phone/state.json").read_text())

    def reply(self, text, minutes=1, **more):
        self.now += timedelta(minutes=minutes)
        self.hub.post(more.pop("number", None) or self.state["day"]["number"], text, self.now, **more)
        self.now += timedelta(seconds=40)
        self.run()
        return self.hub.sent[-1][1]

    def mail(self, *messages, **more):
        lines = "\n".join(phone.seal(phone.prepare(m | {"model": "made-up"}, self.skills), PUBLIC) for m in messages)
        return self.reply(lines, number=self.state["mailbox"], **more)

    def week_one(self):
        return [{"kind": "test", "skill": k, "week": 1, "questions": questions(10, k)} for k in self.skills]

    def practice(self):
        self.run()
        self.reply("Start")
        self.reply("abcda bcda- 4", 3)
        return self.reply("7.5 3 0")

    def rows(self, name):
        path = self.root / "human-model/raw" / name
        return s.read_csv(path) if path.exists() else []

    def letters(self, right):
        """Letters with `right` correct answers for the open test, found by opening the seal as the program would."""
        st = self.state
        a = st["active"]
        if a["items"] == 10:
            qs = phone.unseal(st["tests"][a["id"]]["sealed"], KEY)["questions"]
        else:
            qs = phone.unseal(st["pairs"][a["id"][:-1]]["sealed"], KEY)["tests"]["AB".index(a["id"][-1])]
        return "".join(q["answer"] if i < right else "ABCD"["ABCD".index(q["answer"]) - 1] for i, q in enumerate(qs))


class Base(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.w = World(folder.name)


class Start(Base):
    def test_practice_and_week_one_tests_by_the_cutoff_give_4_january(self):
        w = self.w
        self.assertIn("Everything works", w.practice())
        self.assertEqual(s.start_date(w.root).date(), s.FALLBACK)        # the tests are still missing
        w.mail(*w.week_one())
        self.assertEqual(s.start_date(w.root).date(), s.PLANNED)
        self.assertEqual(w.rows("tests.csv") + w.rows("daily.csv"), [])   # practice leaves no data

    def test_late_practice_keeps_11_january(self):
        w = self.w
        w.now = phone.CUTOFF - timedelta(minutes=3)
        w.practice()
        w.mail(*w.week_one())
        self.assertEqual(s.start_date(w.root).date(), s.FALLBACK)
        self.assertTrue(w.state["works"])

    def test_wrong_password_stops_and_changes_nothing(self):
        w = self.w
        w.run()
        with self.assertRaises(SystemExit):
            phone.Phone(w.root, w.hub, phone.private_key("another long password"), "owner", w.now).run()


class Refusals(Base):
    def setUp(self):
        super().setUp()
        self.w.practice()
        self.w.mail(*self.w.week_one())
        self.w.now = datetime(2027, 1, 4, 5, 17, tzinfo=s.KUWAIT)
        self.w.run()

    def test_replies_that_cannot_be_used(self):
        w = self.w
        self.assertIn("Reply `start` first", w.reply("ABCDA BCDAB 3"))
        w.reply("start")
        self.assertIn("I count 9", w.reply("ABCDABCDA 3"))
        self.assertIn("focus", w.reply("ABCDABCDAB"))
        self.assertIn("already seen", w.reply("later"))
        self.assertIn("edited", w.reply("ABCDA BCDAB 3", edited=True))
        before = len(w.hub.sent)
        w.reply("ABCDA BCDAB 3", user="stranger")
        self.assertEqual((len(w.hub.sent), w.rows("tests.csv")), (before, []))
        self.assertIn("did not understand", w.reply("hello"))
        self.assertIn("Saved", w.reply("ABCDA BCDA\u2014 3".replace("\u2014", "-")))
        self.assertEqual(len(w.rows("tests.csv")), 1)

    def test_no_question_or_guess_is_stored_in_the_open(self):
        w = self.w
        w.reply("start")
        w.reply(w.letters(7) + " 4", 12)
        tid = w.rows("tests.csv")[0]["test_id"]
        skill = w.rows("tests.csv")[0]["skill"]
        w.mail({"kind": "guess", "skill": skill, "week": 2, "predicted": 0.617})
        text = "".join(p.read_text() for p in w.root.rglob("*") if p.is_file())
        self.assertNotIn("Question ", text)
        self.assertNotIn("0.617", text)
        self.assertEqual(w.rows("tests.csv")[0]["correct"], "7")
        self.assertEqual(w.rows("profile_sessions.csv")[0] | {"entry_id": ""}, dict(entry_id="", corrects="", session_id=tid, kind="skill_test",
                         started_at=w.state["minutes"] and w.rows("profile_sessions.csv")[0]["started_at"], planned_minutes="15", actual_minutes="13",
                         focus="4", stretch_minutes="", stretch_solved="", note=""))

    def test_guess_before_the_last_mark_or_after_sending_is_refused(self):
        w = self.w
        k = "charts/data"                                            # first of Monday's three by name
        self.assertIn("must be guessed after", w.mail({"kind": "guess", "skill": k, "week": 2, "predicted": 0.5}))
        w.reply("start")
        w.reply(w.letters(5) + "3")
        self.assertIn("received", w.mail({"kind": "guess", "skill": k, "week": 2, "predicted": 0.5}))
        self.assertIn("first one stands", w.mail({"kind": "guess", "skill": k, "week": 2, "predicted": 0.9}))
        w.reply("garbage\nsealed:AAAA", number=w.state["mailbox"])
        self.assertIn("could not be opened", w.hub.sent[-1][1])

    def test_a_test_without_a_guess_is_not_sent(self):
        w = self.w
        k = "charts/data"
        w.reply("start")
        w.reply(w.letters(5) + "3")
        w.mail({"kind": "test", "skill": k, "week": 2, "questions": questions(10)})
        w.now += timedelta(days=7)
        w.run()
        self.assertNotIn(k, [x for _, x in phone.Phone(w.root, w.hub, KEY, "owner", w.now).ready()[0]])

    def test_daily_numbers_can_be_corrected_and_follow_the_message(self):
        w = self.w
        first = w.state["day"]["number"]
        w.reply("7.5 3 0")
        w.now += timedelta(days=1)
        w.run()
        w.reply("6 3 0", number=first)                               # a reply under yesterday's message
        self.assertIn("do not fit", w.reply("20 9 1"))
        rows = s.current(w.rows("daily.csv"))
        self.assertEqual([(r["date"], r["sleep_hours"]) for r in rows], [("2027-01-04", "6")])
        self.assertEqual(len(w.rows("daily.csv")), 2)

    def test_a_crash_before_sending_loses_nothing(self):
        w = self.w
        real, w.hub.say = w.hub.say, None                            # GitHub is down
        with self.assertRaises(TypeError):
            w.reply("start")
        w.hub.say = real
        w.run()
        self.assertIn("Question", w.hub.sent[-1][1])


class Chats(Refusals):
    """The question chat and the guess chat, with a made-up model."""

    def fake(self, prompt, model):
        self.prompts.append(prompt)
        if prompt.startswith("Write"):
            self.n += 100
            return questions(70, f"SECRET{self.n}-"), "made-up"
        if prompt.startswith("Answer"):                              # the checker rejects every 7th question
            asked = json.loads(prompt[prompt.index("[{"):])
            return ["?" if x["n"] % 7 == 0 else next(a for a, o in x["options"].items() if o.startswith("right")) for x in asked], "made-up"
        return {line: 0.4321 for line in prompt.split("improvement over time.\n")[1].split("\n\n")[0].split("\n")}, "made-up"

    def chat(self, command):
        self.prompts, self.n, posted, out = [], 0, [], io.StringIO()
        def latest(root, folder):
            for f in ("phone/state.json", "phone/public.key", "human-model/ledger.md", "human-model/raw/tests.csv", "protocol/START_DATE"):
                if (self.w.root / f).exists():
                    (Path(folder) / f).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(self.w.root / f, Path(folder) / f)
            return "x/y"
        with mock.patch.multiple(phone, latest=latest, post=lambda repo, number, lines: posted.extend(lines)), contextlib.redirect_stdout(out), \
                mock.patch.object(phone.write_tests, "__defaults__", (self.fake,)), mock.patch.object(phone.make_guesses, "__defaults__", (self.fake,)):
            phone.chat(self.w.root, command)
        return posted, out.getvalue()

    def test_question_chat_posts_sealed_tests_and_prints_no_question(self):
        posted, shown = self.chat("tests")
        self.assertEqual(len(posted), 80)                            # weeks 2 to 6; week 1 is already there
        self.assertNotIn("SECRET", shown + "".join(posted))
        for line in posted[:5]:
            phone.check(phone.unseal(line, KEY), self.w.skills)
        self.w.reply("\n".join(posted), number=self.w.state["mailbox"])
        self.assertEqual(len(self.w.state["tests"]), 96)
        self.assertIn("no probability", "".join(self.prompts))

    def test_guess_chat_sees_only_marks_and_prints_no_guess(self):
        w = self.w
        self.assertEqual(self.chat("guess")[0], [])
        w.reply("start")
        w.reply(w.letters(7) + " 2", 12)
        posted, shown = self.chat("guess")
        self.assertEqual((len(posted), len(self.prompts)), (1, 1))
        self.assertNotIn("0.43", shown)
        for word in ("Question", "focus", "minutes", "sealed"):
            self.assertNotIn(word, self.prompts[0])
        self.assertIn("received", w.reply(posted[0], number=w.state["mailbox"]))
        self.assertEqual(self.chat("guess")[0], [])                  # not twice


class Everything(Base):
    def test_24_weeks(self):
        w, g = self.w, random.Random(4)
        w.practice()
        w.mail(*w.week_one())
        level = {k: g.uniform(.35, .8) for k in w.skills}
        w.mail(*[{"kind": "test", "skill": k, "week": n, "questions": questions(10, f"{k}{n}")} for k in w.skills for n in range(2, 7)])
        planned_marks, answered = {}, 0
        for day in range(24 * 7):
            w.now = datetime(2027, 1, 4, 5, 17, tzinfo=s.KUWAIT) + timedelta(days=day)
            week = day // 7 + 1
            if 2 <= week <= 8 and not w.state["revealed"]:            # the predictor's morning run
                wanted = (w.root / "phone/WANTED.md").read_text().split("## H1 guesses")[1].split("## ")[0]
                want = [(k, n) for k in w.skills for n in range(2, 7) if f"- {phone.test_id(k, n)}\n" in wanted]
                if want:
                    w.mail(*[{"kind": "guess", "skill": k, "week": n, "predicted": round(level[k], 3)} for k, n in want])
            if week >= 8 and len(w.state["pairs"]) < min(2 * (week - 7), 30) and day % 7 == 2:
                for _ in range(2):
                    n = len(w.state["pairs"]) + 1
                    w.mail({"kind": "pair", "pair": n, "topics": [f"topic {n} one", f"topic {n} two"], "similar_difficulty": True,
                            "tests": [questions(30), questions(30)]})
            w.run()
            away = day in (9, 10, 11)                                 # three missed days, made up later
            while not away and w.now.hour < 12:
                w.reply("start")
                a = w.state["active"]
                if not a:
                    break
                if a["items"] == 10:
                    right = sum(g.random() < level[a["name"]] for _ in range(10))
                    w.reply(w.letters(right) + f" {g.randint(1, 5)}", 14)
                else:
                    n, side = a["id"][:-1], a["id"][-1]
                    ai = (w.state["pairs"][n]["coin"] == "heads") == (side == "A")
                    right = 21 if ai else 18 - int(n) % 2
                    w.reply(w.letters(right), 40)
                answered += 1
            for n, p in w.state["pairs"].items():
                if not p["coin"] or p["marked"]:
                    continue
                since = (w.now.date() - s.when(p["assigned_at"]).astimezone(s.KUWAIT).date()).days
                fixed = "B" if p["coin"] == "heads" else "A"
                for side in "AB":
                    if since in (0, 2, 4):
                        w.reply(f"done {n}{side} 15", 16)
                        if since == 4:
                            w.mail({"kind": "practice", "pair": int(n), "side": side, "questions": ["made-up"]})
                if len(w.state["pairs"][n]["answers"]) == 2:
                    w.mail({"kind": "matches", "pair": int(n), "left_out": {"A": [30], "B": []}})
            if day % 3:
                w.reply("7 3 1")
        out = s.h1(w.rows("tests.csv"), s.read_predictions(w.root / "human-model/ledger.md"), w.skills,
                   s.start_date(w.root), s.start_date(w.root) + timedelta(weeks=8, seconds=-1), draws=2000)
        self.assertEqual((len(w.rows("tests.csv")), out["n"], out["tests_refused"]), (96, 80, 0))
        self.assertEqual((out["late_prediction"], out["early_prediction"], out["no_prediction"]), (0, 0, 0))
        two = s.h2(w.rows("h2_assignments.csv"), w.rows("h2_results.csv"), w.now, s.start_date(w.root) + timedelta(weeks=24, seconds=-1))
        self.assertEqual((len(two["differences"]), two["broken"], two["unfinished"], two["verdict"]), (30, {}, 0, "pass"))
        self.assertEqual(len(w.rows("daily.csv")), 112)
        self.assertFalse([b for _, b in w.hub.sent if "went wrong" in b])
        print(f"\nPractice run on made-up data: {answered} tests answered, {len(w.hub.comments)} messages read, H1 {out['verdict']}, H2 {two['verdict']}")


if __name__ == "__main__":
    unittest.main()
