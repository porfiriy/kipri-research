KIPRI Research | https://kiprihub.com/en/research/shift-patterns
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
