"""KIPRI Research. Python 3.10+, standard library."""
from datetime import date, timedelta
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import csv
import json
import sys

# Days on, days off, final night shifts, nominal hours per shift.
PATTERNS = [(2, 2, 0, 12), (1, 3, 0, 24), (3, 3, 0, 12), (4, 2, 0, 12),
            (4, 4, 0, 12), (5, 2, 0, 8), (2, 2, 1, 12), (4, 4, 2, 12)]
START, END = date(2027, 1, 1), date(2057, 1, 1)
DAY = timedelta(days=1)


def calculate(on, off, nights, hours, anchor):
    block = anchor - (on + off) * DAY
    occupied = set()
    totals = {year: [year, 0, 0, 0, 0] for year in range(START.year, END.year)}
    while block < END:
        for step in range(on):
            day = block + step * DAY
            night = step >= on - nights
            if START <= day < END:
                totals[day.year][1] += 1
                totals[day.year][2] += hours
                totals[day.year][3] += int(night)
            occupied.add(day)
            if (20 if night else 8) + hours > 24:
                occupied.add(day + DAY)
        block += (on + off) * DAY
    saturday = START + ((5 - START.weekday()) % 7) * DAY
    while saturday + DAY < END:
        if saturday not in occupied and saturday + DAY not in occupied:
            totals[saturday.year][4] += 1
        saturday += 7 * DAY
    return list(totals.values())


def main(out):
    out.mkdir(exist_ok=True, parents=True)
    columns = ["year", "shifts", "hours", "nights", "free_weekends"]
    data = []
    with (out / "results.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["on", "off", "nights_per_cycle", "hours_per_shift", "anchor"] + columns)
        for pattern in PATTERNS:
            scenarios = []
            for offset in range(sum(pattern[:2])):
                anchor = START + offset * DAY
                rows = calculate(*pattern, anchor)
                writer.writerows([*pattern, anchor, *row] for row in rows)
                scenarios.append({"anchor": anchor.isoformat(), "rows": rows})
            data.append({"pattern": pattern, "scenarios": scenarios})
    result = {"start": START.isoformat(), "end": (END - DAY).isoformat(),
              "columns": columns, "cycles": data}
    (out / "results.json").write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    with ZipFile(out / "replication.zip", "w", ZIP_DEFLATED) as z:
        for name in ("results.json", "results.csv"):
            z.write(out / name, name)
        z.write(__file__, "shift-study.py")
        z.writestr("README.txt", """KIPRI Research | https://kiprihub.com/en/research/shift-patterns
Python 3.10+ | python3 shift-study.py
Compare output/ with the supplied CSV and JSON. Dates are inclusive.
Anchor = first day after rest. The same cycle extends backwards and forwards.
Pattern = days on, days off, final night shifts, hours per shift. Starts at 08:00 or 20:00.
Counts and nominal hours use the shift start date. No holidays, swaps, leave or DST.
Free weekend = no work from Saturday 00:00 to Monday 00:00. Count in Saturday's year.
All schedules are models. They describe no individual or workplace.

https://kiprihub.com/research/shift-patterns
Выполните python3 shift-study.py и сравните output/ с CSV и JSON в архиве.
Anchor — первый рабочий день после отдыха. Цикл непрерывен в обе стороны.
Параметры — рабочие дни, выходные, ночные смены в конце блока и часы за смену.
Начало в 08:00 или 20:00. Смену и её часы относим к дате начала.
Свободная пара — с 00:00 субботы до 00:00 понедельника без работы. Год по субботе.
Праздники, замены, отпуска и перевод часов не учитываются. Данные расчётные.
""")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("output"))
