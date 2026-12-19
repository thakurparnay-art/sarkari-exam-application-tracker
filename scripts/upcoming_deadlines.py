#!/usr/bin/env python3
"""List upcoming deadlines and summarise application status.

Usage:
    python3 scripts/upcoming_deadlines.py
    python3 scripts/upcoming_deadlines.py --days 14
    python3 scripts/upcoming_deadlines.py --calendar examples/deadline_calendar_example.csv --today 2026-12-19

Dates must be written as YYYY-MM-DD. Uses only the Python standard library.
"""
import argparse
import csv
import datetime as dt
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_rows(path):
    if not os.path.exists(path):
        sys.exit("File not found: " + path)
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]


def parse_date(value):
    try:
        return dt.date.fromisoformat((value or "").strip())
    except ValueError:
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--applications", default=os.path.join(ROOT, "templates", "application_tracker.csv"))
    ap.add_argument("--calendar", default=os.path.join(ROOT, "templates", "deadline_calendar.csv"))
    ap.add_argument("--days", type=int, default=30, help="look-ahead window in days (default 30)")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD), useful for testing")
    args = ap.parse_args()

    today = parse_date(args.today) if args.today else dt.date.today()
    if today is None:
        sys.exit("--today must be YYYY-MM-DD")
    horizon = today + dt.timedelta(days=args.days)

    apps = read_rows(args.applications)
    print("Applications tracked:", len(apps))
    for field, label in (("admit_card_status", "Admit card"), ("answer_key_status", "Answer key"), ("result_status", "Result")):
        cnt = Counter((r.get(field) or "").strip().lower() or "(blank)" for r in apps)
        if cnt:
            print("  " + label + ": " + ", ".join("{} {}".format(k, v) for k, v in cnt.most_common()))

    # Deadlines: calendar rows plus dated fields in the application tracker
    items, bad = [], []
    for r in read_rows(args.calendar):
        raw = (r.get("date") or "").strip()
        d = parse_date(raw)
        done = (r.get("done") or "").strip().lower() in ("yes", "y", "done", "true")
        if d is None:
            if raw and not raw.upper().startswith("YYYY"):
                bad.append(raw)
            continue
        items.append((d, r.get("recruitment", ""), r.get("event", ""), done))
    for r in apps:
        for field, label in (("exam_date", "Exam date"), ("objection_last_date", "Objection last date")):
            d = parse_date(r.get(field))
            if d:
                items.append((d, r.get("recruitment", ""), label + " (from application tracker)", False))

    # If the deadline calendar already lists a date for a recruitment, skip the
    # same date taken from the application tracker, so it is not shown twice.
    cal_keys = set((it[0], (it[1] or "").strip().lower()) for it in items if "(from application tracker)" not in it[2])
    uniq, seen = [], set()
    for it in items:
        if "(from application tracker)" in it[2] and (it[0], (it[1] or "").strip().lower()) in cal_keys:
            continue
        key = (it[0], it[1], it[2])
        if key not in seen:
            seen.add(key)
            uniq.append(it)

    upcoming = sorted(i for i in uniq if not i[3] and today <= i[0] <= horizon)
    overdue = sorted(i for i in uniq if not i[3] and i[0] < today)

    print("")
    print("Upcoming in the next {} days (from {}):".format(args.days, today))
    if not upcoming:
        print("  none")
    for d, rec, ev, _ in upcoming:
        print("  {}  ({:>3} days)  {} - {}".format(d, (d - today).days, rec, ev))

    print("")
    print("Past dates not marked done:")
    if not overdue:
        print("  none")
    for d, rec, ev, _ in overdue:
        print("  {}  {} - {}".format(d, rec, ev))

    if bad:
        print("")
        print("Dates not in YYYY-MM-DD format (skipped): " + ", ".join(bad))


if __name__ == "__main__":
    main()
