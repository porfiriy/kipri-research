"""Reference functions for the three KIPRI Research exercises. Python 3.10+."""
from calendar import monthrange
from datetime import date, timedelta


def alarm_change(before: str, after: str) -> str:
    """Compare literal trigger fields in the experiment. 'none' means absent."""
    if before == after:
        return "same"
    if before == "none":
        return "added"
    if after == "none":
        return "removed"
    return "changed"


def add_months(start: date, n: int) -> date:
    year, index = divmod(start.month - 1 + n, 12)
    year += start.year
    month = index + 1
    return date(year, month, min(start.day, monthrange(year, month)[1]))


def month_gap(start: date) -> int:
    """Direct two-month jump minus two one-month jumps, in days."""
    via_next = add_months(add_months(start, 1), 1)
    return (add_months(start, 2) - via_next).days


def weekend_free(saturday: date, anchor: date, on: int, off: int,
                 nights: int, hours: int) -> bool:
    """Count overlap with [Saturday 00:00, Monday 00:00)."""
    for delta in (-1, 0, 1):
        day = saturday + timedelta(days=delta)
        phase = (day - anchor).days % (on + off)
        if phase >= on:
            continue
        # A shift starting on Saturday or Sunday always touches the weekend.
        if delta >= 0:
            return False
        start_hour = 20 if phase >= on - nights else 8
        if start_hour + hours > 24:
            return False
    return True
