"""All data here is synthetic."""
import contextlib, io, shutil, sys, tempfile, unittest
from datetime import timedelta
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
sys.path.insert(0, str(CODE))
import scoring as s
import user_profile as u

TEMPLATES = ROOT / "protocol" / "templates"


def at(day, hour=9):
    return (s.START + timedelta(days=day, hours=hour)).isoformat()


def session(i, day, kind="skill_test", hour=9, minutes=20, focus="3", stretch="", solved=""):
    return dict(entry_id=f"s{i}", corrects="", session_id=f"x{i}", kind=kind, started_at=at(day, hour),
                planned_minutes="20", actual_minutes=str(minutes), focus=focus, stretch_minutes=stretch,
                stretch_solved=solved)


def probe(n, day, marks, retest=7, topic=None):
    return [dict(entry_id=f"p{n}{part}", corrects="", probe_id=f"p{n}", topic=topic or f"topic {n}", part=part,
                 tested_at=at(d), correct=str(m), total="10")
            for part, d, m in zip(u.PARTS, (day, day, day + retest), marks)]


def free(i, activity="Drawing", enjoyment="4", more="yes"):
    return dict(entry_id=f"f{i}", corrects="", session_id=f"x{i}", activity=activity, enjoyment=enjoyment,
                wanted_to_continue=more)


class Sessions(unittest.TestCase):
    def test_focus_by_time_of_day_leaves_out_the_free_hour(self):
        out = u.sessions([session(1, 0, hour=11, focus="5"), session(2, 0, hour=12, focus="2"),
                          session(3, 1, hour=18, focus="1"), session(4, 1, "free_hour", 18, 60, "5")])
        self.assertEqual({k: v["mean"] for k, v in out["focus_by_time_of_day"].items()},
                         {"morning": 5, "afternoon": 2, "evening": 1})
        self.assertEqual(out["focus_by_kind"]["free_hour"]["mean"], 5)

    def test_added_time_is_flagged_at_2_hours_and_ignores_skill_tests(self):
        week = [session(1, 0, "free_hour", minutes=60), session(2, 1, "probe", minutes=40),
                session(3, 2, "probe_retest", minutes=5), session(4, 3, minutes=160)]
        out = u.sessions(week)
        self.assertEqual((out["added_minutes_by_week"], out["weeks_at_or_over_2_hours"]), ({1: 110}, []))
        out = u.sessions(week + [session(5, 6, "report", 23, 10), session(6, 7, "probe", 0, 40)])
        self.assertEqual((out["added_minutes_by_week"], out["weeks_at_or_over_2_hours"]), ({1: 120, 2: 45}, [1]))

    def test_persistence_separates_solved_from_given_up_and_missed(self):
        out = u.sessions([session(1, 0, "probe", stretch="2", solved="yes"),
                          session(2, 7, "probe", stretch="4", solved="no"),
                          session(3, 14, "probe", stretch="10", solved="no"),
                          session(4, 21, "probe", minutes=0, focus="")])
        self.assertEqual(out["stretch_problems_solved"], 1)
        self.assertEqual(out["minutes_on_unsolved_stretch_problems"], {"n": 2, "mean": 7, "low": 4, "high": 10})
        self.assertEqual(out["sessions_missed"], {"probe": 1})

    def test_bad_rows_rejected(self):
        for rows in ([session(1, 0, "nap")], [session(1, 0, focus="6")], [session(1, 0, focus="12")],
                     [session(1, 0, minutes=-1)], [session(1, 0, "probe", stretch="5", solved="maybe")],
                     [session(1, 0), session(1, 1) | {"entry_id": "s2"}]):
            with self.assertRaises(ValueError):
                u.sessions(rows)


class Probes(unittest.TestCase):
    def test_gain_and_retention_by_hand(self):
        out = u.probes(probe(1, 0, (2, 8, 6)) + probe(2, 7, (4, 6, 6)))
        self.assertEqual(out["points_gained_in_20_minutes"], {"n": 2, "mean": 40, "low": 20, "high": 60})
        self.assertEqual(out["points_change_after_7_days"], {"n": 2, "mean": -10, "low": -20, "high": 0})

    def test_retest_must_be_on_day_7_and_unfinished_probes_wait(self):
        out = u.probes(probe(1, 0, (2, 8, 6), retest=8) + probe(2, 7, (4, 6, 6))[:2])
        self.assertEqual(out["points_gained_in_20_minutes"]["n"], 2)
        self.assertEqual(out["points_change_after_7_days"], {"n": 0})
        self.assertEqual(out["retests_on_the_wrong_day_left_out"], ["p1"])

    def test_bad_rows_rejected(self):
        rows = probe(1, 0, (2, 8, 6))
        for bad in (rows + [rows[0] | {"entry_id": "z"}], [rows[0] | {"part": "later"}],
                    [rows[0], rows[1] | {"topic": "other"}]):
            with self.assertRaises(ValueError):
                u.probes(bad)


class FreeHoursAndOverlap(unittest.TestCase):
    def test_free_hours(self):
        out = u.free_hours([free(1), free(2, "drawing "), free(3, "Chess", "1", "no")])
        self.assertEqual(out["free_hour_activities"], {"drawing": 2, "chess": 1})
        self.assertEqual((out["enjoyment"]["mean"], out["wanted_to_continue"]), (3, "2 of 3"))
        for bad in ([free(1, enjoyment="")], [free(1, more="")], [free(1), free(1) | {"entry_id": "z"}]):
            with self.assertRaises(ValueError):
                u.free_hours(bad)

    def test_reused_topics_are_named(self):
        rows = [r for n, topic in enumerate(("Knots", "knots ", "Algebra", "Birds", "Maps"))
                for r in probe(n, 7 * n, (1, 2, 3), topic=topic)]
        tests = [dict(entry_id="t", corrects="", skill="algebra")]
        pairs = [dict(entry_id="a", corrects="", topic_1="Rivers", topic_2=" BIRDS")]
        self.assertEqual(u.overlaps(rows, tests, pairs),
                         {"repeated_probe_topics": ["knots"], "probe_topics_that_are_tested_skills": ["algebra"],
                          "probe_topics_reused_in_H2": ["birds"]})
        self.assertFalse(any(u.overlaps(rows[-3:], tests, pairs).values()))


class Files(unittest.TestCase):
    def test_templates_match_and_empty_logs_work(self):
        header = lambda n: set((TEMPLATES / n).read_text().strip().split(","))
        self.assertLessEqual(set(session(1, 0)), header("profile_sessions.csv"))
        self.assertLessEqual(set(probe(1, 0, (1, 2, 3))[0]), header("profile_probes.csv"))
        self.assertLessEqual(set(free(1)), header("profile_free_hours.csv"))
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SystemExit):
                u.main(["--root", d])
            raw = Path(d) / "human-model/raw"
            raw.mkdir(parents=True)
            for f in TEMPLATES.glob("profile_*.csv"):
                shutil.copy(f, raw)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                u.main(["--root", d])
        self.assertIn("No verdict", out.getvalue())

    def test_report_covers_every_area(self):
        report = (TEMPLATES / "profile-report.md").read_text()
        for area in ("Interest", "Focus", "Peak hours", "Learning speed", "7-day retention", "Persistence"):
            self.assertIn(f"\n| {area} |", report)

    def test_amendment_leaves_hypotheses_maths_h2_and_stop_rules_alone(self):
        section = lambda text, n: text.split(f"\n## {n}. ")[1].split("\n## ")[0]
        old, new = ((ROOT / "protocol" / f"PLAN-v{v}.md").read_text() for v in ("1.0", "1.1"))
        for n in (2, 3, 4, 6, 7, 8):
            self.assertEqual(section(old, n), section(new, n), f"section {n}")

    def test_later_amendments_leave_rules_and_hypotheses_alone(self):
        section = lambda text, n: text.split(f"\n## {n}. ")[1].split("\n## ")[0]
        old, new = ((ROOT / "protocol" / f"PLAN-v{v}.md").read_text() for v in ("1.1", "1.4"))
        for n in (1, 2, 3, 4, 6, 7, 8):
            self.assertEqual(section(old, n), section(new, n), f"section {n}")

    def test_version_1_5_leaves_the_question_maths_and_stop_rules_alone(self):
        section = lambda text, n: text.split(f"\n## {n}. ")[1].split("\n## ")[0]
        old, new = ((ROOT / "protocol" / f"PLAN-v{v}.md").read_text() for v in ("1.4", "1.5"))
        for n in (1, 4, 7, 12):
            self.assertEqual(section(old, n).strip(), section(new, n).strip(), f"section {n}")

    def test_version_1_6_changes_only_the_split_of_probe_study(self):
        old, new = ((ROOT / "protocol" / f"PLAN-v{v}.md").read_text().split("\n") for v in ("1.5", "1.6"))
        changed = [(a, b) for a, b in zip(old, new, strict=True) if a != b]
        self.assertEqual([b.split(" ")[0] for _, b in changed], ["Version", "**Probe"])
        a, b = changed[1]
        self.assertEqual(a.replace("20 minutes reading", "8 minutes reading").replace("then recalling", "then 12 minutes recalling"), b)
        self.assertEqual((ROOT / "PLAN.md").read_text(), "\n".join(new))


if __name__ == "__main__":
    unittest.main()
