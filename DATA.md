# Data dictionary

UTF-8 CSV with a header and comma delimiter. Dates use YYYY-MM-DD. There are no missing cells. The literal `none` in the ICS results means that no alarm was present. Preserve that string when loading the data.

## [Gregorian calendar arithmetic for 146,097 starting dates, 2000–2399](calendar-400-years/dates.csv)

One row for each starting date in a 400-year Gregorian cycle. Includes the 18th anniversary, elapsed and inclusive counts and the dates reached by adding two months directly or one month twice. Missing days are clamped to the target month’s last day at each step. This is a deterministic calendar model.

Primary key — `start`.

| Column | Type | Meaning |
| --- | --- | --- |
| `start` | date | Starting date, inclusive, 2000-01-01 through 2399-12-31. |
| `birthday_18` | date | Calendar anniversary 18 years later. February 29 becomes February 28 if absent. |
| `elapsed_days` | integer | Days from start to birthday_18, excluding the starting day. |
| `inclusive_dates` | integer | Count of calendar dates including both endpoints. |
| `plus_2_months` | date | Target date reached by adding two months to start in one step. |
| `two_single_months` | date | Target date reached by adding a month twice, clamping at each step. |
| `gap_days` | integer | plus_2_months minus two_single_months in days, from zero to three. |

The range limits starting dates only. Anniversaries can fall in 2417. This model makes no claim about legal age.

## [Annual summaries for a full Gregorian cycle](calendar-400-years/results.csv)

One row per starting year, including leap-year boundaries and counts by interval length.

Primary key — `year`.

| Column | Type | Meaning |
| --- | --- | --- |
| `year` | integer | Starting year from 2000 through 2399. |
| `days` | integer | Number of possible starting dates in the year. |
| `feb28_mar01_elapsed` | integer | Elapsed days from February 28 to March 1. |
| `feb28_mar01_inclusive` | integer | Number of dates from February 28 to March 1 inclusive. |
| `age18_6573` | integer | Number of starts with an 18th anniversary 6573 days later. |
| `age18_6574` | integer | Number of starts with an 18th anniversary 6574 days later. |
| `age18_6575` | integer | Number of starts with an 18th anniversary 6575 days later. |
| `gap_1` | integer | Number of starts with gap_days equal to 1. |
| `gap_2` | integer | Number of starts with gap_days equal to 2. |
| `gap_3` | integer | Number of starts with gap_days equal to 3. |

Subtract the three gap counts from days to recover starts where both methods agree.

## [Rotating shift schedules and full weekends off, 2027–2056](shift-patterns/results.csv)

1,410 annual observations from eight simulated work patterns and 47 combinations of pattern and starting phase over 30 years. Each row counts shifts, hours, nights and entire weekends without work. Overlap includes overnight work from Friday. No employee records, holidays, daylight saving, leave or shift changes.

Primary key — `on`, `off`, `nights_per_cycle`, `hours_per_shift`, `anchor`, `year`.

| Column | Type | Meaning |
| --- | --- | --- |
| `on` | integer | Consecutive dates with a shift start in each cycle. |
| `off` | integer | Consecutive dates without a shift start. Overnight work can still overlap these dates. |
| `nights_per_cycle` | integer | Number of final shifts in each work block that start at 20:00 instead of 08:00. |
| `hours_per_shift` | integer | Nominal duration in hours of each shift. |
| `anchor` | date | First work day of a reference block. Cycle extends before and after this date. |
| `year` | integer | Reporting year from 2027 through 2056. |
| `shifts` | integer | Number of shifts starting in the year. |
| `hours` | integer | Total nominal hours for shifts starting in the year. |
| `nights` | integer | Number of shifts starting at 20:00 in the year. |
| `free_weekends` | integer | Number of Saturdays in the year with no work from Saturday 00:00 until Monday 00:00, excluding Monday. |

The anchor defines the phase of an uninterrupted cycle. Day shifts start at 08:00. Counts by shift start and counts by weekend overlap deliberately answer different questions. Repeated years and phases are not independent samples of workers.

## [iCalendar alarm offsets in khal 0.14.1 and calcurse 4.8.1](ics-reminders/results.csv)

Five ICS fixtures, four alarm offsets and one silent control, imported into separate Linux profiles. Rows compare raw TRIGGER strings stored by khal with two exports from calcurse and list six occurrences at the end of February in 2027–2032. No notification delivery was tested.

Primary key — `input_trigger`.

| Column | Type | Meaning |
| --- | --- | --- |
| `input_trigger` | string | Original VALARM trigger. The literal none indicates a control without VALARM. |
| `khal_stored` | string | Raw trigger in the stored khal file, or none. |
| `calcurse_export` | string | Raw trigger from the first calcurse export, or none. |
| `calcurse_export_warning_600` | string | Raw trigger from the same appointment after setting notification.warning to 600, or none. |
| `dates_both` | string | Six space-separated ISO dates listed by both clients in 2027–2032. |

One event at 09:00 floating time on the last day of February, tested with UTC process settings. The second calcurse export reuses the first import. The raw strings -P300S and -P600S are recorded verbatim. Do not silently convert them into valid duration strings.
