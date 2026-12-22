# KIPRI Research

[По-русски](README.ru.md) · [Study pages](https://kiprihub.com/en/research) · [Data dictionary](DATA.md) · [Download v1.0.0](https://github.com/porfiriy/kipri-research/archive/refs/tags/v1.0.0.zip)

[Try three Python challenges](practice/README.md) · 45 minutes, 23 checks and a teacher guide. [Start in Colab](https://colab.research.google.com/github/porfiriy/kipri-research/blob/main/practice/challenges.ipynb)

Three reproducible studies of dates, work schedules and reminders. The first two compute calendar outcomes. The third records what two specific calendar clients did with the same inputs.

| Question | Data | Method |
| --- | --- | --- |
| When does adding a month twice lose days? | [146,097 dates](calendar-400-years/dates.csv) · [400 annual summaries](calendar-400-years/results.csv) | [Gregorian cycle, 2000–2399](https://kiprihub.com/en/research/calendar-400-years) |
| Can equal working hours leave different numbers of free weekends? | [1,410 annual records](shift-patterns/results.csv) | [Eight simulated schedules, 2027–2056](https://kiprihub.com/en/research/shift-patterns) |
| Does an alarm offset survive calendar import? | [Five results](ics-reminders/results.csv) · [ICS inputs](ics-reminders/inputs) | [khal and calcurse on Linux](https://kiprihub.com/en/research/ics-reminders) |

## Which shifts leave both weekend days free?

With a January 1, 2027 start, day rotations of 2/2, 3/3 and 4/4 yield 391, 522 and 588 full weekends off in 30 years. In 2027, replacing the second day shift in 2/2 with a night shift cuts the count from 13 to zero.

[<img src="https://kiprihub.com/research/shift-patterns/weekends-en.png" alt="Day shifts" width="310">](https://kiprihub.com/research/shift-patterns/weekends-en.png) [<img src="https://kiprihub.com/research/shift-patterns/nights-en.png" alt="Day and night shifts" width="310">](https://kiprihub.com/research/shift-patterns/nights-en.png)

[Try a different start date](https://kiprihub.com/en/research/shift-patterns#compare) · [PDF · A4](https://kiprihub.com/research/shift-patterns/shifts-en.pdf) · [CSV](shift-patterns/results.csv) · [DOI 10.5281/zenodo.25482608](https://doi.org/10.5281/zenodo.25482608)

## Dataset DOIs

Cite the individual dataset you used. Each DOI identifies version 1.0.0.

| Dataset | DOI · Zenodo |
| --- | --- |
| [Calendar arithmetic](https://kiprihub.com/en/research/calendar-400-years) | [10.5281/zenodo.25482588](https://doi.org/10.5281/zenodo.25482588) |
| [Rotating shifts](https://kiprihub.com/en/research/shift-patterns) | [10.5281/zenodo.25482608](https://doi.org/10.5281/zenodo.25482608) |
| [iCalendar imports](https://kiprihub.com/en/research/ics-reminders) | [10.5281/zenodo.25482668](https://doi.org/10.5281/zenodo.25482668) |

## 7,826 shifts each. Who gets the weekend off?

Move a five-day work block from Sunday to Monday. Change the year range or try night shifts, then check month arithmetic and iCalendar alarms.

[See the worked examples](calendar-lab.ipynb) · [Run in Google Colab](https://colab.research.google.com/github/porfiriy/kipri-research/blob/main/calendar-lab.ipynb)

## Try a check in Python

A job starts on January 31, 2027. If a missing day shifts to the last available date, a single two-month step lands on March 31. Two one-month steps land on March 28. Run this from the repository root to find all such differences.

~~~python
import csv
from collections import Counter

with open("calendar-400-years/dates.csv", newline="", encoding="utf-8") as f:
    gaps = Counter(int(r["gap_days"]) for r in csv.DictReader(f))
print(sorted(gaps.items()))
# [(0, 143394), (1, 2000), (2, 400), (3, 303)]
~~~

The paths differ for 2,703 starting dates under that rule. The count says nothing about how frequently real jobs fail.

## Reproduce the results

Run `python3 verify.py` with Python 3.10 or later. It uses the standard library to check file hashes and schemas, regenerate both simulations in temporary directories and validate the recorded alarm results. It uses no network or user calendars.

To perform new imports, install **khal 0.14.1** and **calcurse 4.8.1** on Linux. Run the following from the repository root.

~~~sh
cd ics-reminders
python3 ics-study.py
diff -u observations.json rerun/observations.json
~~~

The importer creates separate temporary profiles because the fixtures share a UID. The test checks dates and raw fields. It does not measure notification delivery. The original trigger spellings are preserved, including the missing T in the observed calcurse outputs.

## Data and citation

All CSVs are UTF-8. [datapackage.json](datapackage.json) describes the tables, types and keys. [SHA256SUMS](SHA256SUMS) covers the study files. The [data dictionary](DATA.md) gives definitions and limits. Results are synthetic calculations or controlled file observations. No personal schedules were collected.

> KIPRI Hub (2026). *KIPRI Research: Gregorian dates, rotating shifts and iCalendar alarms*. Version 1.0.0. [Data and replication code](https://github.com/porfiriy/kipri-research/tree/v1.0.0).

See [CITATION.cff](CITATION.cff). Data and documentation use CC BY 4.0. Python code uses MIT. See [license scope](LICENSE.md).
