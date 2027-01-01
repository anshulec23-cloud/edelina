"""All data here is synthetic."""
import contextlib, io, random, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
sys.path.insert(0, str(CODE))
import backtest
import scoring as s

T0 = datetime(2027, 1, 4, 12, tzinfo=timezone.utc)      # a Monday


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
        for row in (result(1, 0, 11), result(1, 0, 0, 0), result(1, 0, 1) | {"tested_at": "2027-01-04T12:00"}):
            with self.assertRaises(ValueError):
                s.skills([row], T0)


class SignFlip(unittest.TestCase):
    def test_against_exact_values(self):
        self.assertAlmostEqual(s.sign_flip_p([1] * 5), 1 / 32, delta=0.003)
        self.assertAlmostEqual(s.sign_flip_p([3, 2, -1]), 2 / 8, delta=0.006)   # 6 and 4 of 8 flips
        self.assertAlmostEqual(s.sign_flip_p([-1] * 5), 1, delta=0.001)
        self.assertEqual(s.sign_flip_p([0] * 5), 1)


SKILLS = [f"k{i}" for i in range(16)]
W1 = datetime(2027, 1, 4, tzinfo=s.KUWAIT)
END = W1 + timedelta(weeks=8, seconds=-1)


def moment(week, skill, hours=0):
    return (W1 + timedelta(weeks=week, days=skill % 6, hours=10 + skill // 6 + hours)).isoformat()


def h1(tests, preds, needed=80, names=SKILLS):
    return s.h1(tests, preds, names, W1, END, needed=needed, draws=4000)


class H1(unittest.TestCase):
    def data(self, error=0.0, seed=1):
        """16 skills x 6 weeks. The guess misses by `error`; marks jump about, so no formula does well."""
        g, tests, preds = random.Random(seed), [], []
        for w in range(6):
            for k in range(16):
                right = g.choice((1, 9))
                tests.append(dict(entry_id=f"e{w}-{k}", corrects="", test_id=f"t{w}-{k}", tested_at=moment(w, k), skill=f"k{k}", correct=str(right), total="10"))
                if w:
                    preds.append(dict(recorded_at=moment(w, k, -2), test_id=f"t{w}-{k}", skill=f"k{k}", predicted=str(abs(right / 10 - error))))
        return tests, sorted(preds, key=lambda p: p["recorded_at"])

    def test_good_guesses_pass_and_bad_ones_fail(self):
        out = h1(*self.data())
        self.assertEqual((out["n"], out["verdict"], len(out["p"])), (80, "pass", 10))
        self.assertEqual(h1(*self.data(error=.9))["verdict"], "fail")

    def test_every_rival_fails_as_a_guess(self):
        tests, preds = self.data()
        for name in h1(tests, preds)["rival_mae"]:
            known, copies = {}, []
            when = {p["test_id"]: p["recorded_at"] for p in preds}
            for t in sorted(tests, key=lambda r: s.when(r["tested_at"])):
                if t["test_id"] in when:
                    made = s.when(when[t["test_id"]])
                    seen = {k: [m for m in v if m[0] <= made] for k, v in known.items()}
                    value = s.rivals({k: v for k, v in seen.items() if v}, t["skill"], made, s.when(t["tested_at"]))[name]
                    copies.append(dict(recorded_at=made.isoformat(), test_id=t["test_id"], skill=t["skill"], predicted=str(value)))
                known.setdefault(t["skill"], []).append((s.when(t["tested_at"]), int(t["correct"]) / 10, int(t["correct"]), 10))
            out = h1(tests, sorted(copies, key=lambda p: s.when(p["recorded_at"])))
            self.assertAlmostEqual(out["ai_mae"], out["rival_mae"][name], places=3)
            self.assertEqual(out["verdict"], "fail", name)

    def test_rivals_by_hand(self):
        t = lambda week: W1 + timedelta(weeks=week)
        known = {"a": [(t(0), .4, 4, 10), (t(1), .6, 6, 10)], "b": [(t(0), .8, 8, 10)]}
        out = s.rivals(known, "a", t(2), t(2))                   # own 0.5, overall 0.65, halfway 0.575, age 1.5 weeks
        hand = {"beta": (1 + .81 * 4 + .9 * 6) / (2 + 8.1 + 9), "last_score": .6, "halfway_plus_0": .575, "halfway_plus_2": .605, "halfway_plus_8": .695,
                "overall_plus_0": .65, "overall_plus_4": .71, "measured_growth": .575 + (.2 + .1) / 2 * 1.5}
        for k, v in hand.items():
            self.assertAlmostEqual(out[k], v, msg=k)
        self.assertEqual(s.rivals({"a": [(t(0), 1.0, 10, 10)]}, "a", t(1), t(1))["halfway_plus_8"], 1)      # never above 100%

    def test_guess_rows_added_later_with_an_earlier_time_are_refused(self):
        tests, bad = self.data(error=.9)
        good = [p | {"recorded_at": (s.when(p["recorded_at"]) - timedelta(minutes=1)).isoformat()} for p in self.data()[1]]
        with self.assertRaises(ValueError):
            h1(tests, bad + good)
        again = [bad[-1] | {"predicted": "0.1"}]
        self.assertEqual(h1(tests, bad + again)["repeat_predictions_ignored"], 1)

    def test_early_and_late_guesses_do_not_count(self):
        tests, preds = self.data()
        early = [p | {"recorded_at": (W1 + timedelta(days=6, hours=12)).isoformat()} for p in preds]      # all after week 1
        out = h1(tests, early)
        self.assertEqual((out["n"], out["early_prediction"], out["verdict"]), (16, 64, "incomplete"))
        late = [p | {"recorded_at": END.isoformat()} for p in preds]
        self.assertEqual(h1(tests, late)["late_prediction"], 80)

    def test_tests_outside_the_schedule_change_nothing(self):
        tests, preds = self.data()
        extra = [dict(entry_id=f"x{i}", corrects="", test_id=f"x{i}", skill="k0", correct="0", total="10", tested_at=at) | more for i, (at, more) in enumerate([
            (moment(1, 0, -1), {"total": "20"}), (moment(1, 0, -1), {"skill": "other"}), ((W1 - timedelta(days=1)).isoformat(), {}),
            ((END + timedelta(seconds=1)).isoformat(), {}), (moment(6, 0), {})])]                       # the last is a 7th test
        plain, out = h1(tests, preds), h1(tests + extra, preds)
        self.assertEqual(out.pop("tests_refused"), 5)
        plain.pop("tests_refused")
        self.assertEqual(out, plain)

    def test_79_predictions_or_15_skills_are_incomplete(self):
        tests, preds = self.data()
        self.assertEqual(h1(tests, preds[1:])["verdict"], "incomplete")
        self.assertEqual(h1(tests, preds, names=SKILLS[:15])["verdict"], "incomplete")

    def test_bad_predictions_rejected(self):
        tests, preds = self.data()
        for change in ({"predicted": "50"}, {"predicted": "nan"}, {"skill": "k9"}):
            with self.assertRaises(ValueError):
                h1(tests, [preds[0] | change] + preds[1:])

    def test_numbers_in_the_plan(self):
        self.assertEqual((s.H1_SKILLS, s.H1_TESTS, s.H1_ITEMS, s.H1_N, s.H1_MAX_RATIO, s.H1_ALPHA), (16, 6, 10, 80, .95, .2))
        self.assertEqual(len(s.read_skills(ROOT / "human-model/ledger.md")), 16)
        self.assertEqual(s.H1_DEADLINE - s.START, timedelta(weeks=8, seconds=-1))
        self.assertEqual(s.H2_DEADLINE - s.START, timedelta(weeks=24, seconds=-1))
        self.assertIn(s.START.date(), (s.PLANNED, s.FALLBACK))


DEADLINE = T0 + timedelta(days=100)


def pair(i, ai, fixed, coin="heads", **change):
    """Marks out of 30. `change` alters the AI-method result."""
    one, two = f"A{i}", f"B{i}"
    a = dict(entry_id=f"a{i}", corrects="", pair_id=str(i + 1), assigned_at=at(i), topic_1=one, topic_2=two,
             coin=coin, tests_written_at=at(i))
    r = [dict(entry_id=f"r{i}{t}", corrects="", pair_id=str(i + 1), topic=t, study_minutes="45",
              study_ended_at=at(i + 4, 2), tested_at=at(i + 11), correct=str(c), total="30")
         for t, c in zip((one, two) if coin == "heads" else (two, one), (ai, fixed))]
    r[0] |= change
    return a, r


def h2(pairs, now=T0):
    return s.h2([a for a, _ in pairs], [x for _, r in pairs for x in r], now, DEADLINE)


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
        self.assertEqual(out["started_but_not_finished"], ["30"])
        four = h2(pairs[:26], now=DEADLINE + timedelta(days=1))
        self.assertGreaterEqual(four["mean_gain"], 5)
        self.assertLess(four["p"], 0.025)
        self.assertEqual((four["unfinished"], four["verdict"]), (4, "fail"))          # more than 3 unfinished
        self.assertEqual(h2(pairs[:27], now=DEADLINE + timedelta(days=1))["verdict"], "pass")
        out = h2(pairs[:10], now=DEADLINE + timedelta(days=1))
        self.assertEqual(out["unfinished"], 20)                     # 20 were never assigned
        self.assertAlmostEqual(out["mean_gain"], (100 - 200) / 30)

    def test_left_out_questions(self):
        a, r = pair(0, 18, 15)
        r[0] |= {"correct": "12", "total": "20"}                 # 10 practised questions left out
        self.assertEqual(h2([(a, r)])["differences"], {"1": 10})
        r[0] |= {"total": "19"}                                  # 11 left out: unfinished
        out = h2([(a, r)])
        self.assertEqual((out["differences"], out["started_but_not_finished"]), ({}, ["1"]))

    def test_coin_topics_and_numbers_cannot_be_changed(self):
        a, r = pair(0, 10, 20)
        fix = a | {"entry_id": "fix", "corrects": "a0", "coin": "tails"}
        for rows in ([a, fix], [a | {"pair_id": "2"}], [a, a | {"entry_id": "b", "pair_id": "3"}],
                     [a, a | {"entry_id": "b", "pair_id": "2", "assigned_at": at(-1)}]):
            with self.assertRaises(ValueError):
                s.h2(rows, [], T0, DEADLINE)

    def test_fixed_method_must_end_4_days_after_the_coin(self):
        a, r = pair(0, 30, 0)
        r[1] |= {"study_ended_at": at(3, 2), "tested_at": at(10)}
        self.assertIn("fixed method", h2([(a, r)])["broken"]["1"])

    def test_results_after_deadline_and_extra_pairs_ignored(self):
        a, r = pair(0, 30, 0)
        for row in r:
            row["tested_at"] = at(101)
        out = h2([(a, r)], now=DEADLINE + timedelta(days=9))
        self.assertEqual((out["results_after_deadline_ignored"], out["mean_gain"]), (2, -10))
        out = h2([pair(i, 15, 18) for i in range(30)] + [pair(30, 30, 0)])
        self.assertEqual((out["mean_gain"], out["extra_pairs_ignored"]), (-10, 1))

    def test_broken_pair_cannot_help_but_can_hurt(self):
        for change in ({"study_minutes": "90"}, {"study_minutes": "44"}, {"tested_at": at(8)}, {"study_ended_at": at(0, 0.5)},
                       {"total": "31"}):
            out = h2([pair(0, 30, 0, **change)])
            self.assertEqual((out["differences"], list(out["broken"]), out["ties"]), ({"1": 0}, ["1"], 0))
        self.assertEqual(h2([pair(0, 0, 30, study_minutes="90")])["differences"], {"1": -100})

    def test_equal_but_wrong_study_time_breaks_the_pair(self):
        a, r = pair(0, 30, 0)
        for row in r:
            row["study_minutes"] = "60"
        self.assertEqual(h2([(a, r)])["broken"], {"1": "study time was not 45 minutes for each topic"})

    def test_coin_flipped_before_tests_breaks_the_pair(self):
        a, r = pair(0, 30, 0)
        out = h2([(a | {"tests_written_at": at(0, 1)}, r)])      # before study, but after the coin
        self.assertEqual((out["differences"], out["broken"]),
                         ({"1": 0}, {"1": "coin was flipped before the tests were written"}))

    def test_repeated_topic_breaks_the_later_pair(self):
        a, r = pair(1, 30, 0)
        a["topic_1"] = r[0]["topic"] = "a0 "                     # pair 0 used "A0"
        out = h2([pair(0, 30, 0), (a, r)])
        self.assertEqual(out["differences"], {"1": 100, "2": 0})
        self.assertEqual(out["broken"], {"2": "topic already used in an earlier pair"})

    def test_finished_pairs_average_never_changes_the_verdict(self):
        key = "finished_pairs_only_mean_NOT_used_for_verdict"
        pairs = [pair(i, 18, 15) for i in range(22)]
        self.assertNotIn(key, h2(pairs))                         # nothing extra before the verdict
        out = h2(pairs, now=DEADLINE + timedelta(days=1))
        self.assertEqual((out[key], out["verdict"]), (10, "fail"))
        self.assertIsNone(h2([], now=DEADLINE + timedelta(days=1))[key])

    def test_impossible_results_rejected(self):
        for change in ({"pair_id": "zz"}, {"topic": "C"}, {"study_minutes": "0"}):
            with self.assertRaises(ValueError):
                h2([pair(0, 9, 5, **change)])


def economy(emp, wage, years=range(2010, 2026), n=60):
    """Constant yearly growth per occupation, from growth functions of its number."""
    return {y: {str(c): (20_000 * (1 + emp(c)) ** (y - 2010), 100 * (1 + wage(c)) ** (y - 2010))
                for c in range(n)} for y in years}


def h3(data, draws, unchanged=None):
    """All jobs count as unchanged unless a test says otherwise."""
    return s.h3(data, {c for rows in data.values() for c in rows} if unchanged is None else unchanged, draws)


class H3(unittest.TestCase):
    def test_useful_signal_passes(self):
        out = h3(economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100), draws=500)
        self.assertEqual((out["all_jobs"]["test_years"], out["verdict"]), (8, "pass"))
        self.assertGreater(out["all_jobs"]["shortage"], out["all_jobs"]["random_99th_percentile"])

    def test_must_also_win_without_the_changed_jobs(self):
        # Only jobs 0 to 19 get steady pay rises. Without them, shortage ranks exactly like momentum.
        data = economy(lambda c: 5 / 10_000 if c < 20 else c % 7 / 10_000, lambda c: (c < 20) / 50)
        out = h3(data, draws=500, unchanged={str(c) for c in range(20, 60)})
        self.assertEqual([out[k]["verdict"] for k in ("all_jobs", "unchanged_jobs_only")], ["pass", "fail"])
        self.assertEqual(out["verdict"], "fail")
        self.assertEqual(h3(data, draws=500)["verdict"], "pass")

    def test_must_also_win_with_all_jobs(self):
        # Employment in changed jobs 0 to 19 jumps up and down, so a top score is followed by a fall
        data = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100, n=80)
        for y, rows in data.items():
            for c in range(20):
                rows[str(c)] = (20_000 * 9 ** (y % 2), 100)
        out = h3(data, draws=500, unchanged={str(c) for c in range(20, 80)})
        self.assertEqual([out[k]["verdict"] for k in ("all_jobs", "unchanged_jobs_only")], ["fail", "pass"])
        self.assertEqual(out["verdict"], "fail")

    def test_too_few_unchanged_jobs_is_incomplete(self):
        data = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100)
        out = h3(data, draws=20, unchanged={str(c) for c in range(20)})
        self.assertEqual(out, {"all_jobs": {"test_years": 8}, "unchanged_jobs_only": {"test_years": 0},
                               "verdict": "incomplete"})

    def test_must_beat_momentum(self):
        # Wages do not move, so shortage ranks exactly like momentum
        out = h3(economy(lambda c: c / 1000, lambda c: 0), draws=500)
        self.assertGreater(out["all_jobs"]["shortage"], out["all_jobs"]["random_99th_percentile"])
        self.assertEqual((out["all_jobs"]["shortage"], out["verdict"]), (out["all_jobs"]["momentum"], "fail"))

    def test_must_beat_random_rankings(self):
        rng, level = random.Random(3), economy(lambda c: 0, lambda c: 0)
        data = {y: {c: (e * rng.uniform(.9, 1.1), w * rng.uniform(.9, 1.1)) for c, (e, w) in rows.items()}
                for y, rows in level.items()}                       # noise every year, no trends
        out = h3(data, draws=500)
        self.assertLess(out["all_jobs"]["shortage"], out["all_jobs"]["random_99th_percentile"])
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
        dropped = h3(data, draws=20)["all_jobs"]["occupations_dropped"]     # no outcome, then no score
        self.assertEqual(dropped, {y: int(y in (2014, 2019)) for y in range(2013, 2021)})

    def test_needs_every_year_from_2010_to_2025(self):
        full = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100)
        for year in (2010, 2017, 2025):
            out = h3({y: rows for y, rows in full.items() if y != year}, draws=20)
            self.assertEqual(out, {"missing_years": [year], "verdict": "incomplete"})
        self.assertEqual(len(h3({}, 20)["missing_years"]), 16)
        wider = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100, years=range(2005, 2030))
        self.assertEqual(h3(wider, draws=20)["all_jobs"]["test_years"], 8)        # other years are ignored

    def test_needs_8_usable_test_years(self):
        data = economy(lambda c: c % 7 / 1000, lambda c: c % 11 / 100)
        data[2025] = dict(list(data[2025].items())[:20])                # too few outcomes for 2020
        self.assertEqual(h3(data, draws=20),
                         {k: {"test_years": 7} for k in ("all_jobs", "unchanged_jobs_only")} | {"verdict": "incomplete"})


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


class Crosswalk(unittest.TestCase):
    HEAD = "2010 SOC to 2018 SOC,,,\n,,,\n2010 SOC Code,2010 SOC Title,2018 SOC Code,2018 SOC Title\n"

    def read(self, rows):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / backtest.CROSSWALK).write_text(rows)
            return backtest.unchanged_jobs(d)

    def test_split_merged_and_recoded_jobs_are_left_out(self):
        rows = ("11-1011,Same,11-1011 ,Same\n"
                "11-2011,Split (#),11-2011,Part\n11-2011,Split (#),11-2012,Part\n"
                "11-3011,Keeps code,11-3011,Merged (##)\n11-3012,Goes,11-3011,Merged (##)\n"
                "15-1132,Recoded,15-1252,New code\n,,,\nA note without codes,,,\n")
        self.assertEqual(self.read(self.HEAD + rows), {"11-1011"})

    def test_unreadable_files_rejected(self):
        for text in ("a,b\n11-1011,11-1011\n", self.HEAD, self.HEAD + "11-1011,Same,,\n",
                     self.HEAD + "11-1011,Same,11-1011,Same\n11-2011,Split\n"):
            with self.assertRaises(ValueError):
                self.read(text)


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
        rows = [direction(n, (.5, 1), (50, 100), (0, 10)) for n in "ab"]    # always above zero
        out = s.directions(rows)
        self.assertAlmostEqual(out["a"]["first"], 0.5, delta=0.03)
        self.assertEqual(out, s.directions(rows))

    def test_changing_nothing_is_always_an_option_and_scores_zero(self):
        out = s.directions([direction("a", (.1, .1), (100, 100), (20, 20))], draws=10)
        self.assertEqual(out[s.STAY], {"first": 1, "mean_v": 0})
        self.assertEqual(s.directions([]), {})
        with self.assertRaises(ValueError):
            s.directions([direction("Carry on as now", (0, 1), (0, 1), (0, 1))])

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
        self.assertFalse(out["2027-01-04"]["reduce_workload"])          # exactly 7 is not below 7
        self.assertTrue(out["2027-01-11"]["reduce_workload"])
        self.assertEqual(out["2027-01-11"]["days_logged"], 2)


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
            head, rest = template.split("## H2 study plans")
            ledger = root / "human-model/ledger.md"
            day = lambda d, h=0: (s.START + timedelta(days=d, hours=12 + h)).isoformat()
            ledger.write_text(head.rstrip() + f"\n| {day(7, -1)} | t1 | logic | 0.5 | m |\n\n## H2 study plans" + rest)
            (root / "human-model/raw/tests.csv").write_text(
                "entry_id,corrects,test_id,tested_at,skill,correct,total,conditions,note\n"
                f"e0,,t0,{day(0)},logic,4,10,,\ne1,,t1,{day(7)},logic,5,10,,\n")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                s.main(["h1", "--root", d])
            self.assertIn("n: 1\n", out.getvalue())
            self.assertIn("verdict: incomplete", out.getvalue())


if __name__ == "__main__":
    unittest.main()
