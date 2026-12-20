KIPRI Hub | 2026-12-20 | https://kiprihub.com/en/research/ics-reminders
Linux, Python 3.10+, khal 0.14.1 and calcurse 4.8.1 on PATH.
Run python3 ics-study.py to regenerate the five inputs from fixtures/alarm.ics,
test them in isolated temporary profiles and compare rerun/observations.json.
All inputs share one UID. Use a separate empty calendar for each file.
The experiment inspects dates and file contents only. No alarm delivery tested.

Для повтора запустите python3 ics-study.py с указанными выше версиями программ.
Каждый файл проверяется в новом временном профиле. У событий один UID.
При ручной проверке используйте отдельный пустой календарь для каждого файла.
Сравниваются даты и данные в файлах. Доставка сигналов не проверялась.
