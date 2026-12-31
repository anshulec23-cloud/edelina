"""All data here is synthetic."""
import contextlib, io, random, sys, tempfile, unittest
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

    def test_must_also_beat_last_score(self):
        # Marks rise 2 points a day, so the last score is always 2 points out and the formula lags
        tests = [result(i, i, 2 * i, 100) for i in range(41)]
        for share, verdict in ((1, "fail"), (.91, "fail"), (.9, "pass")):
            out = s.h1(tests, [guess(i, i, (2 * i - 2 * share) / 100) for i in range(1, 41)])
            self.assertAlmostEqual(out["last_score_mae"], 0.02)
            self.assertLess(out["ai_mae"], 0.9 * out["beta_mae"])
            self.assertLess(out["p"], 0.05)
            self.assertEqual(out["verdict"], verdict)

    def test_last_score_is_the_latest_before_the_prediction(self):
        tests = [result(0, 0, 2), result(1, 5, 9), result(9, 6, 0, skill="y"), result(2, 7, 5)]
        out = s.h1(tests, [guess(2, 7, .5)])
        self.assertAlmostEqual(out["last_score_mae"], 0.4)       # 9/10, not the older 2/10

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


DEADLINE = T0 + timedelta(days=100)


def pair(i, ai, fixed, coin="heads", **change):
    """Marks out of 30. `change` alters the AI-method result."""
    a = dict(entry_id=f"a{i}", corrects="", pair_id=f"p{i}", assigned_at=at(i), topic_1="A", topic_2="B",
             coin=coin, tests_written_at=at(i))
    r = [dict(entry_id=f"r{i}{t}", corrects="", pair_id=f"p{i}", topic=t, study_minutes="60",
              study_ended_at=at(i, 2), tested_at=at(i + 7), correct=str(c), total="30")
         for t, c in zip("AB" if coin == "heads" else "BA", (ai, fixed))]
    r[0] |= change
    return a, r


def h2(pairs, now=T0):
    return s.h2([a for a, _ in pairs], [x for _, r in pairs for x in r], DEADLINE, now)


class H2(unittest.TestCase):
    def test_needs_5_points_and_a_low_p(self):
        # 3 marks of 30 is 10 points, so 15 gains and 15 ties average exactly 5
        half = [pair(i, 18, 15, "tails" if i % 2 else "heads") for i in range(15)]
        out = h2(half + [pair(i, 15, 15) for i in range(15, 30)])
        self.assertEqual((out["mean_gain"], out["ties"], out["verdict"]), (5, 15, "pass"))
        out = h2(half + [pair(i, 15, 15) for i in range(15, 29)] + [pair(29, 14, 15)])
        self.assertLess(out["p"], 0.025)
        self.assertEqual(out["verdict"], "fail")                    # significant but under 5
        out = h2([pair(i, 30, 0) for i in range(5)] + [pair(i, 15, 15) for i in range(5, 30)])
        self.assertAlmostEqual(out["p"], 1 / 32, delta=0.003)       # 16.7 points but p too high
        self.assertEqual(out["verdict"], "fail")

    def test_unfinished_pairs_wait_then_count_as_minus_10(self):
        a, r = pair(29, 30, 0)
        pairs = [pair(i, 18, 15) for i in range(29)] + [(a, r[:1])]
        self.assertEqual(h2(pairs)["verdict"], "incomplete")
        out = h2(pairs, now=DEADLINE + timedelta(days=1))
        self.assertAlmostEqual(out["mean_gain"], 280 / 30)
        self.assertEqual((out["unfinished"], out["verdict"]), (1, "pass"))
        self.assertEqual(out["only_one_topic_tested"], ["p29"])
        out = h2(pairs[:10], now=DEADLINE + timedelta(days=1))
        self.assertEqual(out["unfinished"], 20)                     # 20 were never assigned
        self.assertAlmostEqual(out["mean_gain"], (100 - 200) / 30)

    def test_abandoning_pairs_can_turn_a_pass_into_a_fail(self):
        after = DEADLINE + timedelta(days=1)
        self.assertEqual(h2([pair(i, 18, 15) for i in range(23)], now=after)["verdict"], "pass")   # 160 / 30
        self.assertEqual(h2([pair(i, 18, 15) for i in range(22)], now=after)["verdict"], "fail")   # 140 / 30

    def test_results_after_deadline_and_extra_pairs_ignored(self):
        out = h2([pair(99, 30, 0)], now=DEADLINE + timedelta(days=9))
        self.assertEqual((out["results_after_deadline_ignored"], out["mean_gain"]), (2, -10))
        out = h2([pair(i, 15, 18) for i in range(30)] + [pair(30, 30, 0)])
        self.assertEqual((out["mean_gain"], out["extra_pairs_ignored"]), (-10, 1))

    def test_broken_pair_cannot_help_but_can_hurt(self):
        for change in ({"study_minutes": "90"}, {"tested_at": at(8)}, {"study_ended_at": at(0, 0.5)},
                       {"total": "31"}):
            out = h2([pair(0, 30, 0, **change)])
            self.assertEqual((out["differences"], list(out["broken"]), out["ties"]), ({"p0": 0}, ["p0"], 0))
        self.assertEqual(h2([pair(0, 0, 30, study_minutes="90")])["differences"], {"p0": -100})

    def test_impossible_results_rejected(self):
        for change in ({"pair_id": "zz"}, {"topic": "C"}, {"study_minutes": "0"}):
            with self.assertRaises(ValueError):
                h2([pair(0, 9, 5, **change)])


def economy(emp, wage, years=range(2010, 2026), n=60):
    """Constant yearly growth per occupation, from growth functions of its number."""
    return {y: {str(c): (20_000 * (1 + emp(c)) ** (y - 2010), 100 * (1 + wage(c)) ** (y - 2010))
                for c in range(n)} for y in years}


class H3(unittest.TestCase):
    def test_useful_signal_passes(self):
        out = s.h3(economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100), draws=500)
        self.assertEqual((out["test_years"], out["verdict"]), (10, "pass"))
        self.assertGreater(out["shortage"], out["random_95th_percentile"])

    def test_must_beat_momentum(self):
        # Wages do not move, so shortage ranks exactly like momentum
        out = s.h3(economy(lambda c: c / 1000, lambda c: 0), draws=500)
        self.assertGreater(out["shortage"], out["random_95th_percentile"])
        self.assertEqual((out["shortage"], out["verdict"]), (out["momentum"], "fail"))

    def test_must_beat_random_rankings(self):
        rng, level = random.Random(3), economy(lambda c: 0, lambda c: 0)
        data = {y: {c: (e * rng.uniform(.9, 1.1), w * rng.uniform(.9, 1.1)) for c, (e, w) in rows.items()}
                for y, rows in level.items()}                       # noise every year, no trends
        out = s.h3(data, draws=500)
        self.assertLess(out["shortage"], out["random_95th_percentile"])
        self.assertEqual(out["verdict"], "fail")

    def test_same_shuffle_in_every_year(self):
        outcome = {str(c): c for c in range(50)}
        panel = ([str(c) for c in range(20)], outcome)
        one, three = (s.random_rankings([panel] * n, draws=200) for n in (1, 3))
        for a, b in zip(one, three):                 # separate shuffles would average out
            self.assertAlmostEqual(a, b)

    def test_histories_stay_within_the_same_years(self):
        # "x" is the only occupation missing from year 2, so its score cannot move
        first = {"x": 100.0} | {str(c): 0.0 for c in range(9)}
        second = {str(c): 0.0 for c in range(9)}
        scores = s.random_rankings([(["x"], first), (["0"], second)], draws=50)
        self.assertEqual(set(scores), {45.0})

    def test_dropped_occupations_are_shown(self):
        data = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100)
        del data[2016]["5"]
        dropped = s.h3(data, draws=20)["occupations_dropped"]
        self.assertEqual(dropped, {y: int(y == 2013) for y in range(2013, 2023)})

    def test_needs_every_year_from_2010_to_2025(self):
        full = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100)
        for year in (2010, 2017, 2025):
            out = s.h3({y: rows for y, rows in full.items() if y != year}, draws=20)
            self.assertEqual(out, {"missing_years": [year], "verdict": "incomplete"})
        self.assertEqual(len(s.h3({})["missing_years"]), 16)
        wider = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100, years=range(2005, 2030))
        self.assertEqual(s.h3(wider, draws=20)["test_years"], 10)       # other years are ignored

    def test_needs_10_usable_test_years(self):
        data = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100)
        data[2025] = dict(list(data[2025].items())[:20])                # too few outcomes for 2022
        self.assertEqual(s.h3(data, draws=20), {"test_years": 9, "verdict": "incomplete"})


class Load(unittest.TestCase):
    HEAD = "OCC_CODE,OCC_GROUP,TOT_EMP,A_MEDIAN\n"

    def load(self, text, *names):
        with tempfile.TemporaryDirectory() as d:
            for n in names or ("oews_2003.csv",):
                (Path(d) / n).write_text(text)
            return backtest.load(d)

    def test_totals_and_unpublished_values_dropped(self):
        rows = ('00-0000,total,"9,000",50\n15-1200,minor,900,60\n13-1020,broad,70,40\n'
                '13-1020,detailed,70,40\n15-1252,detailed,"1,500","90,000"\n29-1141,detailed,500,#\n')
        self.assertEqual(self.load(self.HEAD + rows),
                         {2003: {"13-1020": (70, 40), "15-1252": (1500, 90000)}})
        old = "occ_code,group,tot_emp,a_median\n11-0000,major,900,60\n11-1011,,90,70\n"
        self.assertEqual(self.load(old), {2003: {"11-1011": (90, 70)}})

    def test_wrong_files_rejected(self):
        row = "11-1011,detailed,90,70\n"
        for text, names in ((self.HEAD + row * 2, ()),                         # split by area or industry
                            (self.HEAD.replace("TOT_EMP", "JOBS") + row, ()),  # unknown column name
                            ("OCC_CODE,TOT_EMP,A_MEDIAN\n11-1011,90,70\n", ()),
                            (self.HEAD + row, ("oews_2003.csv", "oews_2003_b.csv"))):
            with self.assertRaises(ValueError):
                self.load(text, *names)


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
