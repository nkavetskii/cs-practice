# Проект: топ фильмов Кинопоиска

Автор: nkavetskii.

## Данные

Взят датасет [Kinopoisk-TOP250](https://www.kaggle.com/datasets/alexandertesemnikov/kinopoisktop250russiandataset) с Kaggle. Файл лежит в `data/source.csv` (250 фильмов).

Вопрос: какие страны и десятилетия дают больше всего фильмов в топ-250 Кинопоиска и как меняется средний рейтинг фильмов со временем?

## Запуск

```bash
cd проект
python -m pip install numpy matplotlib
python src/analysis.py
python src/charts.py
```

`analysis.py` выводит ответы и сохраняет их в `results/answers.txt`.
`charts.py` сохраняет четыре графика в папку `charts/`.

## Дашборд

Дашборд в Yandex DataLens: ссылка — в `dashboard/LINK.txt`, скриншот — `dashboard/dashboard.png`.

## Файлы

- `data/source.csv` — данные
- `src/` — код
- `results/answers.txt` — ответы
- `charts/` — графики
- `report.md` — выводы
