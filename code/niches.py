"""Check, rank and stress-test the sealed niche scores (protocol/world-research/RULES.md). Prints counts only, never contents.

    python code/niches.py check FILE...
    python code/niches.py rank [--deep] [--root REPO]     writes ranking-scan.csv and ranking-scan-uneven.csv, or ranking-deep.csv
    python code/niches.py compare [--root REPO]           second scorer against first
"""
import argparse, csv, random, re, statistics as st, sys
from pathlib import Path

MEASURES = tuple(f"M{i}" for i in range(1, 8))
EVENED = ("M1", "M2", "M4")
MIN_KNOWN, DRAWS, SEED, TOP = 4, 10_000, 0, 10
SCORE = ("niche_id", "measure", "score", "low", "high", "evidence", "period", "region", "source", "source_date", "url",
         "read_as", "proxy", "confidence", "note")
COLUMNS = {
    "list": ("niche_id", "role", "field", "name", "definition", "excludes", "mainly_ai", "order"),
    "batch": SCORE, "second": SCORE, "deep": SCORE, "even": SCORE,
    "matching": ("niche_id", "industry_class", "industry_class_name", "patent_field", "why"),
    "seen": ("niche_id", "in_trend_list", "general_news_hits", "little_discussed", "mainly_ai", "query"),
    "predictions": ("niche_id", "months", "prediction", "measure", "value_now", "value_now_date", "threshold", "trend_would_give",
                    "probability_low", "probability_high", "check_on", "check_source", "would_disprove", "source_url", "read_as"),
}
HEADINGS = {"deep": ("Value chain", "Money", "Bottlenecks", "Who profits", "Entry barriers", "Gaps", "Sources"),
            "attack": ("Case against", "Claims checked", "Score changes", "Verdict", "Sources", "Answer")}
ADVICE = r"\b(you should|we recommend|career\w*|job seekers?|worth entering|good time to)\b"


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f)
        return tuple(rd.fieldnames or ()), list(rd)


def score_problems(rows, measures=MEASURES):
    """Problems in score rows, named by niche and measure only."""
    out, seen = [], {}
    for r in rows:
        where = f"{r['niche_id']} {r['measure']}"
        if None in r or None in r.values():
            out.append(f"{where}: wrong number of cells")
            continue
        if not re.fullmatch(r"N\d{3}", r["niche_id"]) or r["measure"] not in measures:
            out.append(f"{where}: bad id or measure")
            continue
        if r["measure"] in seen.setdefault(r["niche_id"], set()):
            out.append(f"{where}: repeated")
        seen[r["niche_id"]].add(r["measure"])
        if not r["score"]:
            if r["low"] or r["high"] or not r["note"]:
                out.append(f"{where}: an unknown needs empty low and high, and a note")
            continue
        try:
            score, low, high = (float(r[k]) for k in ("score", "low", "high"))
        except ValueError:
            out.append(f"{where}: score, low and high must be numbers")
            continue
        if not 0 <= low <= score <= high <= 5 or score != int(score):
            out.append(f"{where}: need whole score and 0 <= low <= score <= high <= 5")
        if r["read_as"] not in ("full", "calculated", "extract") or r["proxy"] not in ("yes", "no") \
                or r["confidence"] not in ("low", "medium", "high"):
            out.append(f"{where}: read_as, proxy or confidence")
        if (r["read_as"] == "extract" or r["proxy"] == "yes") and (low > max(0, score - 1) or high < min(5, score + 1)):
            out.append(f"{where}: extract or proxy needs a range of 1 point each way")
        if r["read_as"] == "extract" and r["confidence"] == "high":
            out.append(f"{where}: extract cannot be high confidence")
        if not re.match(r"https?://", r["url"]) or not all(r[k] for k in ("evidence", "period", "region", "source", "source_date")):
            out.append(f"{where}: missing evidence, period, region, source, date or URL")
    return out + [f"{n}: {len(m)} of {len(measures)} measures" for n, m in seen.items() if len(m) != len(measures)]


def problems(path):
    path = Path(path)
    kind = path.parent.name if path.parent.name in ("deep", "attack", "predictions") else path.stem.split("-")[0]
    if path.suffix == ".md":
        text = path.read_text(encoding="utf-8")
        if kind not in HEADINGS:
            return ["unknown kind of file"]
        out = [f"section '{h}' missing" for h in HEADINGS[kind] if not re.search(rf"^## (\d+\. )?{h}", text, re.M | re.I)]
        if not re.search(r"https?://", text) or not re.search(r"\b(full|calculated|extract)\b", text):
            out.append("no URL or no read-as marks")
        return out + (["advice wording"] if re.search(ADVICE, text, re.I) else [])
    if kind not in COLUMNS:
        return ["unknown kind of file"]
    header, rows = read(path)
    if header != COLUMNS[kind]:
        return [f"columns must be: {','.join(COLUMNS[kind])}"]
    if not rows:
        return ["empty"]
    if COLUMNS[kind] is SCORE:
        return score_problems(rows, EVENED if kind == "even" else MEASURES)
    optional = {"excludes"}
    out = [f"{r['niche_id']}: empty or extra cell" for r in rows
           if None in r or any(not v for k, v in r.items() if k not in optional)]
    if out:
        return out
    if kind == "list":
        ids = [r["niche_id"] for r in rows]
        out += ["repeated id"] if len(set(ids)) != len(ids) else []
        out += ["bad role or mainly_ai"] if any(r["role"] not in ("main", "reserve") or r["mainly_ai"] not in ("yes", "no")
                                                for r in rows) else []
    if kind == "seen":
        for r in rows:
            hits = r["general_news_hits"]
            little = "yes" if r["in_trend_list"] == "no" and hits.isdigit() and int(hits) <= 3 else "no"
            if not hits.isdigit() or r["little_discussed"] != little or r["mainly_ai"] not in ("yes", "no"):
                out.append(f"{r['niche_id']}: little_discussed does not follow the rule")
    if kind == "predictions":
        if sorted(r["months"] for r in rows) != ["12", "24"]:
            out.append("needs one 12-month and one 24-month row")
        for r in rows:
            try:
                ok = 0 <= float(r["probability_low"]) < float(r["probability_high"]) <= 1
            except ValueError:
                ok = False
            if not ok or not re.fullmatch(r"\d{4}-\d\d-\d\d", r["check_on"]):
                out.append(f"{r['months']} months: probability range or check date")
    return out


def table(rows):
    """{niche: {measure: (score, low, high)}}, unknowns left out."""
    out = {}
    for r in rows:
        n = out.setdefault(r["niche_id"], {})
        if r["score"]:
            n[r["measure"]] = tuple(float(r[k]) for k in ("score", "low", "high"))
    return out


def order(points, scores):
    return sorted(points, key=lambda n: (-round(points[n], 9), -len(scores[n]), n))


def base_ranking(scores, pool=None):
    """Equal weights. Unknowns take the median known score of the same measure in the pool. Returns (points, unranked)."""
    ranked = {n: s for n, s in scores.items() if len(s) >= MIN_KNOWN}
    pool = {n: s for n, s in (pool or scores).items() if len(s) >= MIN_KNOWN} | ranked
    fill = {m: st.median([s[m][0] for s in pool.values() if m in s] or [2.5]) for m in MEASURES}
    points = {n: st.fmean(s[m][0] if m in s else fill[m] for m in MEASURES) for n, s in ranked.items()}
    return points, sorted(set(scores) - set(ranked))


def stress(scores, pool=None, draws=DRAWS, seed=SEED, vary_scores=False):
    """Ranks of each ranked niche under random weightings (exponentials, so every mix of weights is equally likely)."""
    rng = random.Random(seed)
    ranked = {n: s for n, s in scores.items() if len(s) >= MIN_KNOWN}
    pool = {n: s for n, s in (pool or scores).items() if len(s) >= MIN_KNOWN} | ranked
    known = {m: [s[m][0] for s in pool.values() if m in s] or [2.5] for m in MEASURES}
    middle = {m: st.median(known[m]) for m in MEASURES}
    ranks = {n: [] for n in ranked}
    for _ in range(draws):
        w = [rng.expovariate(1) for _ in MEASURES]
        points = {}
        for n, s in ranked.items():
            if vary_scores:
                v = [rng.uniform(*s[m][1:]) if m in s else rng.choice(known[m]) for m in MEASURES]
            else:
                v = [s[m][0] if m in s else middle[m] for m in MEASURES]
            points[n] = sum(a * b for a, b in zip(w, v)) / sum(w)
        for i, n in enumerate(order(points, ranked), 1):
            ranks[n].append(i)
    out = {}
    for n, r in ranks.items():
        r.sort()
        out[n] = {"median": r[draws // 2], "low": r[int(.05 * draws)], "high": r[int(.95 * draws)],
                  "top10": sum(x <= TOP for x in r) / draws}
    return out


def label(share):
    return "robust" if share >= .8 else "moderate" if share >= .5 else "fragile"


def load_rows(folder, pattern):
    rows = []
    for f in sorted(folder.glob(pattern)):
        bad = problems(f)
        if bad:
            raise ValueError(f"{f.name}: {'; '.join(bad[:5])}")
        rows += read(f)[1]
    ids = [(r["niche_id"], r["measure"]) for r in rows]
    if len(set(ids)) != len(ids):
        raise ValueError(f"a niche is scored twice in {pattern}")
    return rows


def load(folder, pattern):
    return table(load_rows(folder, pattern))


def own(rows):
    """Known scores about the niche itself, not a wider field."""
    out = {}
    for r in rows:
        out[r["niche_id"]] = out.get(r["niche_id"], 0) + (bool(r["score"]) and r["proxy"] == "no")
    return out


def even_out(rows, wide):
    """Use the common wide figure where the scanner's own score is unknown or itself a proxy (RULES.md, Evening out)."""
    wide = {(r["niche_id"], r["measure"]): r for r in wide}
    return [wide.get((r["niche_id"], r["measure"]), r) if not r["score"] or r["proxy"] == "yes" else r for r in rows]


def write_ranking(out, rows, pool=None):
    scores, known = table(rows), own(rows)
    points, unranked = base_ranking(scores, pool)
    a, b = stress(scores, pool), stress(scores, pool, vary_scores=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rank", "niche_id", "base_score", "known_scores", "own_scores", "A_median_rank", "A_rank_5pct", "A_rank_95pct",
                    "A_share_top10", "A_label", "B_median_rank", "B_rank_5pct", "B_rank_95pct", "B_share_top10"])
        ranked = order(points, scores)
        for i, n in enumerate(ranked, 1):
            w.writerow([i, n, f"{points[n]:.3f}", len(scores[n]), known[n], *(a[n][k] for k in ("median", "low", "high")),
                        f"{a[n]['top10']:.3f}", label(a[n]["top10"]), *(b[n][k] for k in ("median", "low", "high")),
                        f"{b[n]['top10']:.3f}"])
        for n in unranked:
            w.writerow(["not enough data", n, "", len(scores[n]), known[n]] + [""] * 9)
    return ranked, len(unranked)


def rank(root, deep=False):
    base = root / "world" / "sealed" / "niches"
    raw, wide = load_rows(base / "scores", "batch-*.csv"), load_rows(base / "scores", "even-*.csv")
    scan = even_out(raw, wide)
    if deep:
        rows = load_rows(base / "scores", "deep-*.csv")
        ranked, short = write_ranking(base / "ranking-deep.csv", rows, table(scan) | table(rows))
        return {"ranked": len(ranked), "not_enough_data": short, "weightings": DRAWS}
    ranked, short = write_ranking(base / "ranking-scan.csv", scan)
    plain, plain_short = write_ranking(base / "ranking-scan-uneven.csv", raw)
    return {"ranked": len(ranked), "not_enough_data": short, "ranked_without_evening": len(plain),
            "not_enough_data_without_evening": plain_short, "same_in_top_30": len(set(ranked[:30]) & set(plain[:30])),
            "same_in_top_10": len(set(ranked[:10]) & set(plain[:10])), "weightings": DRAWS}


def compare(root):
    """How close the blind second scorer is to the first, over measures both could score."""
    folder = root / "world" / "sealed" / "niches" / "scores"
    first, second = load(folder, "batch-*.csv"), load(folder, "second-*.csv")
    gaps = [abs(first[n][m][0] - s[m][0]) for n, s in second.items() for m in s if m in first.get(n, {})]
    known = [(m in first.get(n, {})) == (m in s) for n, s in second.items() for m in MEASURES]
    within = sum(g <= 1 for g in gaps) / len(gaps)
    return {"niches": len(second), "pairs": len(gaps), "mean_gap": round(st.fmean(gaps), 2), "within_1_point": round(within, 2),
            "same_known_or_unknown": round(st.fmean(known), 2), "reliable": within >= .7}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sealed niche scores. Prints counts only.")
    ap.add_argument("command", choices=("check", "rank", "compare"))
    ap.add_argument("files", nargs="*", type=Path)
    ap.add_argument("--deep", action="store_true")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    a = ap.parse_args(argv)
    try:
        if a.command == "check":
            bad = {f.name: p for f in a.files if (p := problems(f))}
            for name, p in bad.items():
                print(f"{name}: {len(p)} problems: {'; '.join(p[:20])}")
            if bad:
                sys.exit(1)
            print(f"{len(a.files)} files OK")
        else:
            print(rank(a.root, a.deep) if a.command == "rank" else compare(a.root))
    except (ValueError, FileNotFoundError) as e:
        sys.exit(f"Stopped: {e}")


if __name__ == "__main__":
    main()
