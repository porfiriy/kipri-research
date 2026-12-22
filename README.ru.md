# KIPRI Research

[English](README.md) · [Описание исследований](https://kiprihub.com/research) · [Скачать версию 1.0.0](https://github.com/porfiriy/kipri-research/archive/refs/tags/v1.0.0.zip)

[Три задачи на Python](practice/README.ru.md) · 45 минут, 23 проверки и руководство для преподавателя. [Начать в Colab](https://colab.research.google.com/github/porfiriy/kipri-research/blob/main/practice/challenges.ru.ipynb)

В первых двух исследованиях результаты рассчитаны по заданным правилам. В третьем зафиксировано поведение двух версий программ для Linux. Личные календари пользователей не использовались.

## Что можно проверить

- [Интервалы между датами](https://kiprihub.com/research/calendar-400-years). Если на каждом шаге переносить отсутствующее число на конец месяца, два шага по месяцу и один шаг на два месяца дают разные даты в 2 703 случаях из 146 097. [Все даты](calendar-400-years/dates.csv) · [Сводка по годам](calendar-400-years/results.csv)
- [Смены и выходные](https://kiprihub.com/research/shift-patterns). При старте 1 января 2027 года дневные графики 2/2, 3/3 и 4/4 за 30 лет дают по 5 480 смен. Полностью свободных пар суббота–воскресенье получается 391, 522 и 588 соответственно. [Таблица по годам](shift-patterns/results.csv)
- [Импорт напоминаний](https://kiprihub.com/research/ics-reminders). В пяти файлах даты совпали, но четыре разных интервала при экспорте из calcurse 4.8.1 дали одну строку TRIGGER. Проверялись поля файлов. Фактическое время доставки уведомлений не измерялось. [Исходные файлы](ics-reminders/inputs) · [Результаты](ics-reminders/results.csv)

## Как смены меняют выходные

За 30 лет при старте 1 января 2027 года дневные графики 2/2, 3/3 и 4/4 дают 391, 522 и 588 полных уикендов. В 2027 году замена второй дневной смены на ночную при графике 2/2 сокращает число полных уикендов с 13 до 0.

[<img src="https://kiprihub.com/research/shift-patterns/weekends-ru.png" alt="Дневные смены" width="310">](https://kiprihub.com/research/shift-patterns/weekends-ru.png) [<img src="https://kiprihub.com/research/shift-patterns/nights-ru.png" alt="Дневные и ночные" width="310">](https://kiprihub.com/research/shift-patterns/nights-ru.png)

[Проверить свою дату](https://kiprihub.com/research/shift-patterns#compare) · [PDF · A4](https://kiprihub.com/research/shift-patterns/shifts-ru.pdf) · [CSV](shift-patterns/results.csv) · [DOI 10.5281/zenodo.25482608](https://doi.org/10.5281/zenodo.25482608)

## По 7 826 смен. У кого свободны выходные?

Сдвиньте начало рабочей недели с воскресенья на понедельник. Меняйте годы и ночные смены, затем проверьте расчёт месяцев и экспорт напоминаний.

[Посмотреть расчёты](calendar-lab.ru.ipynb) · [Запустить в Google Colab](https://colab.research.google.com/github/porfiriy/kipri-research/blob/main/calendar-lab.ru.ipynb)

## DOI наборов данных

Для цитирования выберите набор, который использовали. Все три записи относятся к версии 1.0.0.

| Набор | DOI · Zenodo |
| --- | --- |
| [Календарные интервалы](https://kiprihub.com/research/calendar-400-years) | [10.5281/zenodo.25482588](https://doi.org/10.5281/zenodo.25482588) |
| [Графики смен](https://kiprihub.com/research/shift-patterns) | [10.5281/zenodo.25482608](https://doi.org/10.5281/zenodo.25482608) |
| [Импорт ICS](https://kiprihub.com/research/ics-reminders) | [10.5281/zenodo.25482668](https://doi.org/10.5281/zenodo.25482668) |

## Повторение

Распакуйте архив и запустите из его корня `python3 verify.py` с Python 3.10 или новее. Скрипт проверит контрольные суммы, столбцы, расчёты и сохранённые наблюдения. Интернет и дополнительные пакеты для этой проверки не нужны.

Для повторного импорта в Linux нужны khal 0.14.1 и calcurse 4.8.1. Выполните `python3 ics-reminders/ics-study.py` и сравните `ics-reminders/rerun/observations.json` с `ics-reminders/observations.json`. Для каждого файла создаются отдельные временные профили.

[Описание полей](DATA.md) · [Машиночитаемая схема](datapackage.json) · [Как цитировать](CITATION.cff)

При использовании укажите KIPRI Hub, [версию набора](https://github.com/porfiriy/kipri-research/tree/v1.0.0), [лицензию CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) и внесённые изменения. Для скриптов Python действует [MIT](LICENSE-MIT). [Область действия лицензий](LICENSE.md).
