"""All data here is synthetic."""
import contextlib, io, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
sys.path.insert(0, str(CODE))
import backtest
import scoring as s

T0 = datetime(2030, 1, 7, 12, tzinfo=timezone.utc)      # a Monday


def at(days, hours=0):
    return (T0 + timedelta(days=days, hours=hours)).isoformat()


def result(i, day, correct, total=10, skill="x", corrects=""):
    return dict(entry_id=f"e{i}", corrects=corrects, test_id=f"t{i}", tested_at=at(day),
                skill=skill, correct=str(correct), total=str(total))


def guess(i, day, predicted, skill="x"):
    return dict(recorded_at=at(day, -1), test_id=f"t{i}", skill=skill, predicted=str(predicted))


class Corrections(unittest.TestCase):
    def test_correction_replaces_and_can_chain(self):
        rows = [result(1, 0, 1), result(2, 0, 2, corrects="e1"), result(3, 0, 3, corrects="e2")]
        self.assertEqual([r["entry_id"] for r in s.current(rows)], ["e3"])
        self.assertEqual(len(rows), 3)

    def test_bad_corrections_rejected(self):
        for rows in ([result(1, 0, 1, corrects="e9")], [result(1, 0, 1), result(1, 0, 1)],
                     [result(1, 0, 1), result(2, 0, 1, corrects="e1"), result(3, 0, 1, corrects="e1")]):
            with self.assertRaises(ValueError):
                s.current(rows)


class Skill(unittest.TestCase):
    def test_decay_by_hand(self):
        out = s.skills([result(1, 0, 8), result(2, 14, 5), result(3, 21, 10)], T0 + timedelta(days=14))["x"]
        self.assertAlmostEqual(out["a"], 1 + 0.81 * 8 + 5)      # two weeks old, then new; e3 is later
        self.assertAlmostEqual(out["b"], 1 + 0.81 * 2 + 5)
        self.assertAlmostEqual(out["mean"], out["a"] / (out["a"] + out["b"]))

    def test_bad_input(self):
        for row in (result(1, 0, 11), result(1, 0, 0, 0), result(1, 0, 1) | {"tested_at": "2030-01-07T12:00"}):
            with self.assertRaises(ValueError):
                s.skills([row], T0)


class SignFlip(unittest.TestCase):
    def test_against_exact_values(self):
        self.assertAlmostEqual(s.sign_flip_p([1] * 5), 1 / 32, delta=0.003)
        self.assertAlmostEqual(s.sign_flip_p([3, 2, -1]), 2 / 8, delta=0.006)   # 6 and 4 of 8 flips
        self.assertAlmostEqual(s.sign_flip_p([-1] * 5), 1, delta=0.001)
        self.assertEqual(s.sign_flip_p([0] * 5), 1)


class H1(unittest.TestCase):
    def data(self, n, ratio, perfect=0):
        """Each AI error is `ratio` times the formula's error; the first `perfect` are zero."""
        tests = [result(i, i, 2 if i % 2 else 8) for i in range(n + 1)]
        preds = []
        for i in range(1, n + 1):
            actual = 0.2 if i % 2 else 0.8
            beta = s.skills(tests, T0 + timedelta(days=i, hours=-1))["x"]["mean"]
            preds.append(guess(i, i, actual + (0 if i <= perfect else ratio) * (beta - actual)))
        return tests, preds

    def test_needs_10_percent(self):
        out = s.h1(*self.data(40, 0.9))
        self.assertEqual((out["verdict"], out["n"]), ("pass", 40))
        self.assertAlmostEqual(out["ai_mae"], 0.9 * out["beta_mae"])
        out = s.h1(*self.data(40, 0.91))                         # significant but too small
        self.assertLess(out["p"], 0.05)
        self.assertEqual(out["verdict"], "fail")

    def test_needs_significance(self):
        # Perfect on 4 tests and level on 36: over 10% lower, but the exact p is 1/16
        out = s.h1(*self.data(40, 1.0, perfect=4))
        self.assertLess(out["ai_mae"], 0.9 * out["beta_mae"])
        self.assertAlmostEqual(out["p"], 1 / 16, delta=0.004)
        self.assertEqual(out["verdict"], "fail")

    def test_39_is_incomplete_and_41st_is_ignored(self):
        self.assertEqual(s.h1(*self.data(39, 0))["verdict"], "incomplete")
        tests, preds = self.data(41, 0.9)
        preds[-1]["predicted"] = "1"
        self.assertEqual(s.h1(tests, preds)["verdict"], "pass")

    def test_formula_copy_fails(self):
        self.assertEqual(s.h1(*self.data(40, 1.0))["verdict"], "fail")

    def test_formula_uses_only_results_before_the_prediction(self):
        tests = [result(0, 0, 8), result(1, 5, 0), result(2, 7, 5)]
        early = guess(2, 7, .5) | {"recorded_at": at(4)}         # before test 1 was taken
        w = 0.9 ** (4 / 7)
        out = s.h1(tests, [early])
        self.assertAlmostEqual(out["beta_mae"], (1 + 8 * w) / (2 + 10 * w) - 0.5)

    def test_exclusions_are_counted(self):
        tests = [result(0, 0, 5), result(1, 1, 5), result(2, 2, 5), result(3, 3, 5)]
        late = guess(2, 2, 0.5) | {"recorded_at": at(2)}         # same moment as the test
        out = s.h1(tests, [guess(0, 0, .5), late, guess(3, 3, .5), guess(3, 3.01, .9), guess(7, 7, .5)])
        self.assertEqual([out[k] for k in ("no_earlier_score", "no_prediction", "late_prediction", "n",
                          "repeat_predictions_ignored", "predictions_without_result", "ai_mae")],
                         [1, 1, 1, 1, 1, 1, 0])

    def test_percentages_and_skill_mismatch_rejected(self):
        tests = [result(0, 0, 5), result(1, 1, 5)]
        for p in (guess(1, 1, 50), guess(1, 1, .5, skill="y")):
            with self.assertRaises(ValueError):
                s.h1(tests, [p])


def pair(i, ai, fixed, coin="heads", **change):
    a = dict(entry_id=f"a{i}", corrects="", pair_id=f"p{i}", assigned_at=at(i), topic_1="A", topic_2="B",
             coin=coin, tests_written_at=at(i))
    r = [dict(entry_id=f"r{i}{t}", corrects="", pair_id=f"p{i}", topic=t, study_minutes="60",
              study_ended_at=at(i, 2), tested_at=at(i + 7), correct=str(c), total="10")
         for t, c in zip("AB" if coin == "heads" else "BA", (ai, fixed))]
    r[0] |= change
    return a, r


def h2(pairs):
    return s.h2([a for a, _ in pairs], [x for _, r in pairs for x in r])


class H2(unittest.TestCase):
    def test_plan_probabilities(self):
        self.assertAlmostEqual(s.binom_tail(20, 15, 0.5), 0.0207, places=4)
        self.assertAlmostEqual(s.binom_tail(20, 15, 0.75), 0.6172, places=4)

    def test_15_wins_pass_and_ties_do_not_count(self):
        pairs = [pair(i, 9, 5, "tails" if i % 2 else "heads") for i in range(15)]
        rest = [pair(i, 5, 5) for i in range(15, 20)]
        self.assertEqual(h2(pairs + rest)["verdict"], "pass")
        out = h2(pairs[:14] + [pair(14, 5, 5)] + rest)
        self.assertEqual((out["wins"], out["verdict"]), (14, "fail"))

    def test_incomplete_then_extra_pairs_ignored(self):
        self.assertEqual(h2([pair(i, 9, 5) for i in range(19)])["verdict"], "incomplete")
        a, r = pair(19, 9, 5)
        self.assertEqual(h2([pair(i, 9, 5) for i in range(19)] + [(a, r[:1])])["verdict"], "incomplete")
        out = h2([pair(i, 5, 9) for i in range(20)] + [pair(20, 9, 5)])
        self.assertEqual((out["wins"], out["extra_pairs_ignored"]), (0, 1))

    def test_broken_protocol_is_not_a_win(self):
        for change in ({"study_minutes": "90"}, {"tested_at": at(8)}, {"study_ended_at": at(0, 0.5)}):
            out = h2([pair(0, 9, 5, **change)])
            self.assertTrue(out["outcomes"]["p0"].startswith("broken"), change)
            self.assertEqual(out["wins"], 0)

    def test_unknown_pair_or_topic_rejected(self):
        for change in ({"pair_id": "zz"}, {"topic": "C"}):
            with self.assertRaises(ValueError):
                h2([pair(0, 9, 5, **change)])


class H3(unittest.TestCase):
    def test_strictly_better(self):
        rows = lambda *xs: [(2000 + i, x, 0, 0) for i, x in enumerate(xs)]
        self.assertEqual(s.h3({"shortage": rows(.1, .4), "momentum": rows(.2, .2)})["verdict"], "pass")
        self.assertEqual(s.h3({"shortage": rows(.2), "momentum": rows(.2)})["verdict"], "fail")
        self.assertEqual(s.h3({})["verdict"], "incomplete")

    def test_reads_real_backtest_output(self):
        # Wages rise fastest where employment growth is only average, so the rules differ
        data = {y: {str(c): (20_000 * (1 + c / 1000) ** (y - 2000), 100 * (1 + (c % 7) / 100) ** (y - 2000))
                    for c in range(40)} for y in (2000, 2003, 2006)}
        out = s.h3(backtest.run(data))
        self.assertEqual((out["test_years"], out["verdict"]), (1, "pass"))


def direction(name, p, b, c, **change):
    row = dict(direction=name, period="1y", money_unit="USD")
    for k, (lo, hi) in zip("pbc", (p, b, c)):
        row |= {f"{k}_low": str(lo), f"{k}_high": str(hi)}
    return row | change


class Directions(unittest.TestCase):
    def test_fixed_values(self):
        out = s.directions([direction("a", (.5, .5), (100, 100), (10, 10)),
                            direction("b", (.1, .1), (100, 100), (10, 10))], draws=10)
        self.assertEqual((out["a"]["first"], out["b"]["first"]), (1, 0))
        self.assertAlmostEqual(out["a"]["mean_v"], 40)

    def test_identical_options_split_and_seed_repeats(self):
        rows = [direction(n, (0, 1), (0, 100), (0, 10)) for n in "ab"]
        out = s.directions(rows)
        self.assertAlmostEqual(out["a"]["first"], 0.5, delta=0.03)
        self.assertEqual(out, s.directions(rows))

    def test_bad_rows_rejected(self):
        good = direction("a", (0, 1), (0, 1), (0, 1))
        for rows in ([direction("a", (0, 2), (0, 1), (0, 1))], [direction("a", (0, 1), (5, 1), (0, 1))],
                     [good, good], [good, good | {"direction": "b", "money_unit": "KWD"}]):
            with self.assertRaises(ValueError):
                s.directions(rows)


class Sleep(unittest.TestCase):
    def test_weeks(self):
        hours = ["7"] * 7 + ["7", "6.9", ""]
        rows = [dict(entry_id=str(i), corrects="", date=(T0 + timedelta(days=i)).date().isoformat(),
                     sleep_hours=h) for i, h in enumerate(hours)]
        out = s.sleep(rows)
        self.assertFalse(out["2030-01-07"]["reduce_workload"])          # exactly 7 is not below 7
        self.assertTrue(out["2030-01-14"]["reduce_workload"])
        self.assertEqual(out["2030-01-14"]["days_logged"], 2)


class Files(unittest.TestCase):
    def test_templates_work_and_hold_no_data(self):
        t = ROOT / "protocol" / "templates"
        for f in t.glob("*.csv"):
            self.assertEqual(s.read_csv(f), [], f.name)
        header = lambda n: (t / n).read_text().strip().split(",")
        a, r = pair(0, 9, 5)
        self.assertLessEqual(set(a), set(header("h2_assignments.csv")))
        self.assertLessEqual(set(r[0]), set(header("h2_results.csv")))
        self.assertLessEqual(set(result(1, 0, 1)), set(header("tests.csv")))
        self.assertLessEqual(set(direction("a", (0, 1), (0, 1), (0, 1))), set(header("directions.csv")))
        self.assertLessEqual({"entry_id", "corrects", "date", "sleep_hours"}, set(header("daily.csv")))

    def test_ledger_and_command_line(self):
        template = (ROOT / "human-model" / "ledger.md").read_text()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "human-model/raw").mkdir(parents=True)
            with self.assertRaises(SystemExit):
                s.main(["h1", "--root", d])
            head, rest = template.split("## Results")
            ledger = root / "human-model/ledger.md"
            ledger.write_text(head.rstrip() + f"\n| {at(1, -1)} | t1 | x | 0.5 | m |\n\n## Results" + rest)
            (root / "human-model/raw/tests.csv").write_text(
                "entry_id,corrects,test_id,tested_at,skill,correct,total,conditions,note\n"
                f"e0,,t0,{at(0)},x,4,10,,\ne1,,t1,{at(1)},x,5,10,,\n")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                s.main(["h1", "--root", d])
            self.assertIn("n: 1\n", out.getvalue())
            self.assertIn("verdict: incomplete", out.getvalue())


if __name__ == "__main__":
    unittest.main()
