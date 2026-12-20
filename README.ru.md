# KIPRI Research

[English](README.md) · [Описание исследований](https://kiprihub.com/research) · [Скачать версию 1.0.0](https://github.com/porfiriy/kipri-research/archive/refs/tags/v1.0.0.zip)

В первых двух исследованиях результаты рассчитаны по заданным правилам. В третьем зафиксировано поведение двух версий программ для Linux. Личные календари пользователей не использовались.

## Что можно проверить

- [Интервалы между датами](https://kiprihub.com/research/calendar-400-years). Если на каждом шаге переносить отсутствующее число на конец месяца, два шага по месяцу и один шаг на два месяца дают разные даты в 2 703 случаях из 146 097. [Все даты](calendar-400-years/dates.csv) · [Сводка по годам](calendar-400-years/results.csv)
- [Смены и выходные](https://kiprihub.com/research/shift-patterns). При старте 1 января 2027 года дневные графики 2/2, 3/3 и 4/4 за 30 лет дают по 5 480 смен. Полностью свободных пар суббота–воскресенье получается 391, 522 и 588 соответственно. [Таблица по годам](shift-patterns/results.csv)
- [Импорт напоминаний](https://kiprihub.com/research/ics-reminders). В пяти файлах даты совпали, но четыре разных интервала при экспорте из calcurse 4.8.1 дали одну строку TRIGGER. Проверялись поля файлов. Фактическое время доставки уведомлений не измерялось. [Исходные файлы](ics-reminders/inputs) · [Результаты](ics-reminders/results.csv)

## Повторение

Распакуйте архив и запустите из его корня `python3 verify.py` с Python 3.10 или новее. Скрипт проверит контрольные суммы, столбцы, расчёты и сохранённые наблюдения. Интернет и дополнительные пакеты для этой проверки не нужны.

Для повторного импорта в Linux нужны khal 0.14.1 и calcurse 4.8.1. Выполните `python3 ics-reminders/ics-study.py` и сравните `ics-reminders/rerun/observations.json` с `ics-reminders/observations.json`. Для каждого файла создаются отдельные временные профили.

[Описание полей](DATA.md) · [Машиночитаемая схема](datapackage.json) · [Как цитировать](CITATION.cff)

При использовании укажите KIPRI Hub, [версию набора](https://github.com/porfiriy/kipri-research/tree/v1.0.0), [лицензию CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) и внесённые изменения. Для скриптов Python действует [MIT](LICENSE-MIT). [Область действия лицензий](LICENSE.md).
