"""KIPRI Research | Gregorian calendar | Python 3.10+, no extra packages."""
import csv
import io
import json
import sys
from calendar import monthrange
from datetime import date, timedelta
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def add_months(start, count):
    extra, month = divmod(start.month - 1 + count, 12)
    year = start.year + extra
    last = monthrange(year, month + 1)[1]
    return date(year, month + 1, min(start.day, last))


def main(out):
    out.mkdir(exist_ok=True, parents=True)
    summary = []
    rows = io.StringIO(newline="")
    writer = csv.writer(rows)
    writer.writerow(["start", "birthday_18", "elapsed_days", "inclusive_dates",
                     "plus_2_months", "two_single_months", "gap_days"])
    for year in range(2000, 2400):
        start = date(year, 1, 1)
        days = (date(year + 1, 1, 1) - start).days
        feb = (date(year, 3, 1) - date(year, 2, 28)).days
        stats = dict(year=year, days=days, feb28_mar01_elapsed=feb, feb28_mar01_inclusive=feb + 1,
                     age18_6573=0, age18_6574=0, age18_6575=0, gap_1=0, gap_2=0, gap_3=0)
        for i in range(days):
            origin = start + timedelta(days=i)
            # An absent February 29 anniversary is taken on February 28.
            try:
                birthday = origin.replace(year=year + 18)
            except ValueError:
                assert (origin.month, origin.day) == (2, 29)
                birthday = date(year + 18, 2, 28)
            elapsed = (birthday - origin).days
            direct = add_months(origin, 2)
            chained = add_months(add_months(origin, 1), 1)
            gap = (direct - chained).days
            stats[f"age18_{elapsed}"] += 1
            if gap:
                stats[f"gap_{gap}"] += 1
            writer.writerow([origin, birthday, elapsed, elapsed + 1, direct, chained, gap])
        summary.append(stats)

    with (out / "results.csv").open("w", encoding="utf-8", newline="") as f:
        yearly = csv.DictWriter(f, fieldnames=list(summary[0]))
        yearly.writeheader()
        yearly.writerows(summary)
    (out / "results.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    with ZipFile(out / "replication.zip", "w", ZIP_DEFLATED) as z:
        for name in ("results.json", "results.csv"):
            z.write(out / name, name)
        z.writestr("dates.csv", rows.getvalue())
        z.write(__file__, "calendar-study.py")
        z.writestr("README.txt", """KIPRI Research | https://kiprihub.com/en/research/calendar-400-years
Run python3 calendar-study.py (Python 3.10+). Compare output/results.csv and
output/results.json to the supplied summaries, and dates.csv inside each ZIP.
Each date in 2000-2399 is one starting point, including February 29.
An absent date is clamped to the last day of the target month. Results may extend
into 2417. age18_N counts 18th birthdays after N elapsed days. gap_N counts
starts where +2 months lands N days later than two separate +1 month steps.
Inclusive dates count both endpoints. These are calendar examples, not legal rules.

https://kiprihub.com/research/calendar-400-years
Выполните python3 calendar-study.py и сравните results.csv и results.json из
output с исходными, а dates.csv внутри нового ZIP с исходным dates.csv.
Одна строка на каждую начальную дату 2000–2399 годов. Результаты до 2417 года.
Если числа нет, берём последнее число целевого месяца. age18_N — число дат,
от которых до 18-летия проходит N дней. gap_N — число дат, для которых +2 месяца
даёт результат на N дней позже двух шагов по месяцу. inclusive_dates включает
обе границы. Модель не устанавливает юридический возраст.
""")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("output"))
