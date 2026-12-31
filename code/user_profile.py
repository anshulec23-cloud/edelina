"""Summarise the week 1-6 user profile logs (PLAN.md section 11). Exploratory: it gives no verdict.

    python code/user_profile.py [--root REPO]

Kept apart from scoring.py so that nothing here can touch H1, H2 or H3.
"""
import argparse, statistics as st, sys
from collections import Counter, defaultdict
from datetime import timedelta
from pathlib import Path

from scoring import START, current, read_csv, score, when

ADDED = ("free_hour", "probe", "probe_retest", "report")     # work the profile adds; skill tests are H1's
KINDS = ADDED + ("skill_test",)
PARTS = ("before", "after", "day7")
MAX_MINUTES, LOGGING_MINUTES = 120, 5                        # added time must stay under 2 hours a week


def same(text):
    return " ".join(text.casefold().split())


def block(t):
    return "morning" if t.hour < 12 else "afternoon" if t.hour < 18 else "evening"


def summary(values):
    return {"n": len(values), "mean": round(float(st.fmean(values)), 1),
            "low": round(float(min(values)), 1), "high": round(float(max(values)), 1)} if values else {"n": 0}


def rating(row, column):
    if row[column] not in "12345" or len(row[column]) != 1:
        raise ValueError(f"{column} must be 1 to 5 in entry {row['entry_id']}")
    return int(row[column])


def yes(row, column):
    if row[column] not in ("yes", "no"):
        raise ValueError(f"{column} must be yes or no in entry {row['entry_id']}")
    return row[column] == "yes"


def sessions(rows):
    """Focus, peak hours, persistence and the time the profile adds."""
    focus, blocks, weeks, missed = defaultdict(list), defaultdict(list), Counter(), Counter()
    gave_up, solved, seen = [], 0, set()
    for r in current(rows):
        kind, t, minutes = r["kind"], when(r["started_at"]), float(r["actual_minutes"])
        if kind not in KINDS or not 0 <= minutes <= 1440:
            raise ValueError(f"bad kind or minutes in entry {r['entry_id']}")
        if r["session_id"] in seen:
            raise ValueError(f"session {r['session_id']} is logged twice; use a correction")
        seen.add(r["session_id"])
        if kind in ADDED:
            weeks[(t - START) // timedelta(weeks=1) + 1] += minutes
        if minutes == 0:
            missed[kind] += 1
            continue
        if r["focus"]:
            focus[kind].append(rating(r, "focus"))
            if kind != "free_hour":              # chosen fun would make its usual time of day look like a peak
                blocks[block(t)].append(focus[kind][-1])
        if r["stretch_minutes"]:
            if yes(r, "stretch_solved"):
                solved += 1
            else:
                gave_up.append(float(r["stretch_minutes"]))
    return {"focus_by_kind": {k: summary(v) for k, v in sorted(focus.items())},
            "focus_by_time_of_day": {k: summary(v) for k, v in sorted(blocks.items())},
            "sessions_missed": dict(missed), "stretch_problems_solved": solved,
            "minutes_on_unsolved_stretch_problems": summary(gave_up),
            "added_minutes_by_week": {w: m + LOGGING_MINUTES for w, m in sorted(weeks.items())},
            "weeks_at_or_over_2_hours": [w for w, m in sorted(weeks.items()) if m + LOGGING_MINUTES >= MAX_MINUTES]}


def probes(rows):
    """Points gained in one 20-minute study session, and points lost or gained 7 days later."""
    found = defaultdict(dict)
    for r in current(rows):
        if r["part"] not in PARTS or r["part"] in found[r["probe_id"]]:
            raise ValueError(f"bad or repeated part in entry {r['entry_id']}")
        if any(same(o["topic"]) != same(r["topic"]) for o in found[r["probe_id"]].values()):
            raise ValueError(f"probe {r['probe_id']} has two topics")
        found[r["probe_id"]][r["part"]] = r
    gain, change, wrong_day = [], [], []
    for name, p in found.items():
        points = {part: 100 * score(r) for part, r in p.items()}
        if {"before", "after"} <= set(p):
            gain.append(points["after"] - points["before"])
        if {"after", "day7"} <= set(p):
            if (when(p["day7"]["tested_at"]).date() - when(p["after"]["tested_at"]).date()).days == 7:
                change.append(points["day7"] - points["after"])
            else:
                wrong_day.append(name)
    return {"points_gained_in_20_minutes": summary(gain), "points_change_after_7_days": summary(change),
            "retests_on_the_wrong_day_left_out": wrong_day}


def free_hours(rows):
    rows = current(rows)
    wanted = {r["session_id"]: yes(r, "wanted_to_continue") for r in rows}
    if len(wanted) != len(rows):
        raise ValueError("a free hour is logged twice; use a correction")
    return {"free_hour_activities": dict(Counter(same(r["activity"]) for r in rows)),
            "enjoyment": summary([rating(r, "enjoyment") for r in rows]),
            "wanted_to_continue": f"{sum(wanted.values())} of {len(wanted)}"}


def overlaps(probe_rows, tests, assignments):
    """Probe topics whose name is repeated, a tested skill or an H2 topic. Similar content needs a human."""
    by_probe = {r["probe_id"]: same(r["topic"]) for r in current(probe_rows)}
    skills = {same(r["skill"]) for r in current(tests)}
    h2 = {same(r[t]) for r in current(assignments) for t in ("topic_1", "topic_2")}
    return {"repeated_probe_topics": sorted(t for t, n in Counter(by_probe.values()).items() if n > 1),
            "probe_topics_that_are_tested_skills": sorted(set(by_probe.values()) & skills),
            "probe_topics_reused_in_H2": sorted(set(by_probe.values()) & h2)}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Summarise the user profile logs. Exploratory, no verdict.")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    raw = ap.parse_args(argv).root / "human-model" / "raw"
    read = lambda name: read_csv(raw / name) if (raw / name).exists() else []
    try:
        probe_rows = read_csv(raw / "profile_probes.csv")
        out = (sessions(read_csv(raw / "profile_sessions.csv")) | probes(probe_rows)
               | free_hours(read_csv(raw / "profile_free_hours.csv"))
               | overlaps(probe_rows, read("tests.csv"), read("h2_assignments.csv")))
    except FileNotFoundError as e:
        sys.exit(f"No data yet: {e.filename} does not exist.")
    except ValueError as e:
        sys.exit(f"Cannot summarise: {e}")
    print("Exploratory. No verdict.")
    for k, v in out.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
