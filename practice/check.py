"""Compare a local solution with the published CSV files, offline."""
import argparse
import csv
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        yield from csv.DictReader(stream)


def expect(got, expected, key):
    if type(got) is not type(expected) or got != expected:
        raise AssertionError(f"{key}: expected {expected!r}, got {got!r}")


def check_alarms(fn):
    count = 0
    for row in rows("ics-reminders/results.csv"):
        before = row["input_trigger"]
        for column in ("khal_stored", "calcurse_export", "calcurse_export_warning_600"):
            expected = "same" if column == "khal_stored" or before == "none" else "changed"
            expect(fn(before, row[column]), expected, (before, column))
            count += 1
    expect(count, 15, "alarm comparisons")
    print("5 recorded inputs, 15 comparisons passed")


def check_dates(fn):
    count = 0
    for row in rows("calendar-400-years/dates.csv"):
        start = date.fromisoformat(row["start"])
        gap = (date.fromisoformat(row["plus_2_months"]) -
               date.fromisoformat(row["two_single_months"])).days
        expect(fn(start), gap, start)
        count += 1
    expect(count, 146097, "dates")
    print("146,097 calendar dates passed")


def check_shifts(fn):
    count = 0
    for row in rows("shift-patterns/results.csv"):
        year = int(row["year"])
        anchor = date.fromisoformat(row["anchor"])
        params = [int(row[k]) for k in ("on", "off", "nights_per_cycle", "hours_per_shift")]
        first = date(year, 1, 1)
        saturday = first + timedelta(days=(5 - first.weekday()) % 7)
        free = 0
        while saturday.year == year:
            result = fn(saturday, anchor, *params)
            if type(result) is not bool:
                raise TypeError(f"Expected bool for {saturday}, got {result!r}")
            free += result
            saturday += timedelta(days=7)
        expect(free, int(row["free_weekends"]), (year, anchor, params))
        count += 1
    expect(count, 1410, "annual totals")
    print("1,410 annual weekend totals passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--answers", action="store_true", help="Check your local answers.py")
    if parser.parse_args().answers:
        if not Path(__file__).with_name("answers.py").is_file():
            parser.error("Create practice/answers.py with your three functions and imports first.")
        import answers as solutions
    else:
        import solutions
    check_alarms(solutions.alarm_change)
    check_dates(solutions.month_gap)
    check_shifts(solutions.weekend_free)
