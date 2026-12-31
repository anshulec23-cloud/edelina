"""All data here is synthetic."""
import contextlib, csv, io, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import niches as x


def row(n, m, score="3", low=None, high=None, **kw):
    r = dict.fromkeys(x.SCORE, "a") | dict(niche_id=n, measure=m, score=score, low=score if low is None else low,
        high=score if high is None else high, url="https://example.org", read_as="full", proxy="no", confidence="low")
    return r | kw


def niche(n, scores, **kw):
    """Seven rows; None is unknown."""
    return [row(n, m, "" if s is None else str(s), **kw) for m, s in zip(x.MEASURES, scores)]


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, x.SCORE)
        w.writeheader()
        w.writerows(rows)


class Checks(unittest.TestCase):
    def test_good_rows_and_unknowns_pass(self):
        self.assertEqual(x.score_problems(niche("N001", (0, 1, 2, 3, 4, 5, None))), [])

    def test_bad_rows_are_named_without_contents(self):
        good = niche("N001", (3,) * 7)
        for change in (dict(score="6"), dict(low="4"), dict(score="2.5", low="2", high="3"), dict(read_as="extract"), dict(proxy="yes"),
                       dict(read_as="extract", low="2", high="4", confidence="high"), dict(url=""), dict(source_date=""),
                       dict(score="", low="", high="", note=""), dict(score="", note="n")):
            out = x.score_problems([good[0] | change] + good[1:])
            self.assertEqual(len(out), 1, change)
            self.assertTrue(out[0].startswith("N001 M1: "))
        self.assertEqual(x.score_problems(good[1:]), ["N001: 6 of 7 measures"])

    def test_extract_range_stops_at_the_ends_of_the_scale(self):
        rows = niche("N001", (3,) * 7)
        for score, low, high in (("0", "0", "1"), ("5", "4", "5")):
            self.assertEqual(x.score_problems([row("N001", "M1", score, low, high, read_as="extract")] + rows[1:]), [])


class Ranking(unittest.TestCase):
    def test_missing_is_the_median_not_zero(self):
        s = x.table(niche("N001", (4,) * 7) + niche("N002", (4, 4, 4, 4, None, None, None)) + niche("N003", (2,) * 7)
                    + niche("N004", (5, 5, 5, None, None, None, None)))
        points, unranked = x.base_ranking(s)
        self.assertEqual(points["N001"], 4)
        self.assertAlmostEqual(points["N002"], (4 * 4 + 3 * 3) / 7)
        self.assertEqual(unranked, ["N004"])
        self.assertEqual(x.order(points, s), ["N001", "N002", "N003"])

    def test_a_niche_that_wins_everything_is_first_under_every_weighting(self):
        s = x.table([r for i in range(1, 13) for r in niche(f"N{i:03}", (5 if i == 1 else 2,) * 7)])
        out = x.stress(s, draws=200)
        self.assertEqual((out["N001"]["low"], out["N001"]["high"], out["N001"]["top10"]), (1, 1, 1))
        self.assertEqual(out["N012"]["top10"], 0)            # ties go to the lower number

    def test_opposite_niches_split_the_weightings(self):
        s = x.table(niche("N001", (5, 0, 5, 0, 5, 0, 2)) + niche("N002", (0, 5, 0, 5, 0, 5, 2)))
        for vary in (False, True):
            self.assertEqual({v["low"] for v in x.stress(s, draws=500, vary_scores=vary).values()}, {1})
            self.assertEqual({v["high"] for v in x.stress(s, draws=500, vary_scores=vary).values()}, {2})

    def test_labels(self):
        self.assertEqual([x.label(v) for v in (.8, .79, .5, .49)], ["robust", "moderate", "moderate", "fragile"])


class EveningOut(unittest.TestCase):
    def test_wide_figures_replace_only_unknowns_and_proxies(self):
        rows = niche("N001", (5, 4, 3, None, 3, 3, 3))
        rows[1] |= dict(proxy="yes", low="3", high="5")
        wide = [row("N001", m, "1", "0", "2", proxy="yes") for m in x.EVENED]
        out = x.table(x.even_out(rows, wide))["N001"]
        self.assertEqual([out[m][0] for m in x.MEASURES], [5, 1, 3, 1, 3, 3, 3])
        self.assertEqual(x.own(x.even_out(rows, wide)), {"N001": 5})
        self.assertEqual(x.score_problems(wide, x.EVENED), [])
        self.assertEqual(x.score_problems(wide[:2], x.EVENED), ["N001: 2 of 3 measures"])


class Files(unittest.TestCase):
    def test_rank_and_compare_print_no_contents(self):
        with tempfile.TemporaryDirectory() as d:
            scores = Path(d) / "world/sealed/niches/scores"
            write(scores / "batch-01.csv", niche("N001", (4,) * 7) + niche("N002", (2, 2, 2, None, None, None, None)))
            write(scores / "second-01.csv", niche("N001", (4, 3, 1, 4, 4, 4, None)))
            write(scores / "deep-001.csv", niche("N001", (1,) * 7))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                x.main(["rank", "--root", d])
                x.main(["rank", "--deep", "--root", d])
                x.main(["compare", "--root", d])
            self.assertNotIn("N001", out.getvalue())
            ranking = (scores.parent / "ranking-scan.csv").read_text()
            self.assertTrue((scores.parent / "ranking-scan-uneven.csv").exists())
            self.assertIn("1,N001,4.000", ranking)
            self.assertIn("not enough data,N002", ranking)
            self.assertIn("1,N001,1.000", (scores.parent / "ranking-deep.csv").read_text())
            self.assertEqual(x.compare(Path(d)), {"niches": 1, "pairs": 6, "mean_gap": .67, "within_1_point": .83,
                                                  "same_known_or_unknown": .86, "reliable": True})

    def test_a_niche_scored_twice_stops_the_ranking(self):
        with tempfile.TemporaryDirectory() as d:
            for b in ("01", "02"):
                write(Path(d) / f"world/sealed/niches/scores/batch-{b}.csv", niche("N001", (4,) * 7))
            with self.assertRaises(SystemExit):
                x.main(["rank", "--root", d])


if __name__ == "__main__":
    unittest.main()
