KIPRI Research | https://kiprihub.com/en/research/calendar-400-years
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
