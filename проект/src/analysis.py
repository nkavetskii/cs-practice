"""Анализ датасета Kinopoisk TOP250 и запись ответов."""

from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from load_data import DEFAULT_CSV_PATH, load_rows

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ANSWERS_PATH = PROJECT_ROOT / "results" / "answers.txt"
CURRENT_YEAR = 2026


def count_rows(rows: list[dict]) -> int:
    """Возвращает число прочитанных строк с фильмами."""
    return len(rows)


def average_rating(rows: list[dict]) -> float:
    """Средний рейтинг фильмов по версии Кинопоиска."""
    if not rows:
        return 0.0
    total = sum(float(row["rating_ball"]) for row in rows)
    return total / len(rows)


def count_by_country(rows: list[dict]) -> dict[str, int]:
    """Число фильмов в топе по странам производства."""
    return dict(Counter(row["country"] for row in rows))


def top_country(rows: list[dict]) -> tuple[str, int]:
    """Страна с наибольшим числом фильмов в топе."""
    counts = count_by_country(rows)
    if not counts:
        return "", 0
    return min(counts.items(), key=lambda item: (-item[1], item[0]))


def country_stats(rows: list[dict]) -> dict[str, dict[str, float | int]]:
    """Количество фильмов и средний рейтинг для каждой страны."""
    ratings_by_country: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        ratings_by_country[row["country"]].append(float(row["rating_ball"]))

    stats: dict[str, dict[str, float | int]] = {}
    for country, values in ratings_by_country.items():
        stats[country] = {
            "count": len(values),
            "average_rating": sum(values) / len(values),
        }
    return stats


def compare_countries(
    rows: list[dict], first: str = "США", second: str = "СССР"
) -> dict[str, dict[str, float | int]]:
    """Сравнивает две страны по числу фильмов и среднему рейтингу."""
    stats = country_stats(rows)
    return {
        first: stats.get(first, {"count": 0, "average_rating": 0.0}),
        second: stats.get(second, {"count": 0, "average_rating": 0.0}),
    }


def decade_of(year: int) -> int:
    """Возвращает первое десятилетие, к которому относится год."""
    return (year // 10) * 10


def films_by_decade(rows: list[dict]) -> dict[int, int]:
    """Число фильмов в топе по десятилетиям."""
    counts = Counter(decade_of(int(row["year"])) for row in rows)
    return dict(sorted(counts.items()))


def average_rating_by_decade(rows: list[dict]) -> dict[int, float]:
    """Средний рейтинг фильмов по десятилетиям."""
    ratings: dict[int, list[float]] = defaultdict(list)
    for row in rows:
        ratings[decade_of(int(row["year"]))].append(float(row["rating_ball"]))
    return {
        decade: sum(values) / len(values)
        for decade, values in sorted(ratings.items())
    }


def films_by_year(rows: list[dict]) -> dict[int, int]:
    """Число фильмов в топе по годам выпуска."""
    counts = Counter(int(row["year"]) for row in rows)
    return dict(sorted(counts.items()))


def peak_decade(rows: list[dict]) -> tuple[int, int]:
    """Десятилетие с наибольшим числом фильмов в топе."""
    counts = films_by_decade(rows)
    if not counts:
        return 0, 0
    return max(counts.items(), key=lambda item: (item[1], -item[0]))


def top_year(rows: list[dict]) -> tuple[int, int]:
    """Год с наибольшим числом фильмов в топе."""
    counts = films_by_year(rows)
    if not counts:
        return 0, 0
    return max(counts.items(), key=lambda item: (item[1], -item[0]))


def film_age(year: int, current_year: int = CURRENT_YEAR) -> int:
    """Возраст фильма: вычисляется как current_year - год выпуска."""
    return current_year - year


def average_age(rows: list[dict], current_year: int = CURRENT_YEAR) -> float:
    """Средний возраст фильмов в топе на указанный год."""
    if not rows:
        return 0.0
    ages = [film_age(int(row["year"]), current_year) for row in rows]
    return sum(ages) / len(ages)


def plural_films(count: int) -> str:
    """Склонение слова «фильм» после числа."""
    if count % 10 == 1 and count % 100 != 11:
        return "фильм"
    if count % 10 in (2, 3, 4) and count % 100 not in (12, 13, 14):
        return "фильма"
    return "фильмов"


def build_answers(rows: list[dict], current_year: int = CURRENT_YEAR) -> list[str]:
    """Формирует строки для файла results/answers.txt."""
    if not rows:
        return ["Строк в файле: 0"]

    ratings_sum = sum(float(row["rating_ball"]) for row in rows)
    avg_rating = average_rating(rows)
    top_country_name, top_country_count = top_country(rows)
    decade, decade_count = peak_decade(rows)
    decade_ratings = average_rating_by_decade(rows)
    year, year_count = top_year(rows)
    comparison = compare_countries(rows, "США", "СССР")
    usa, ussr = comparison["США"], comparison["СССР"]
    age = average_age(rows, current_year)

    return [
        f"Строк в файле: {count_rows(rows)}",
        (
            f"Средний рейтинг фильмов: {avg_rating:.3f} "
            f"(сумма рейтингов: {ratings_sum:.2f})"
        ),
        (
            f"Страна с наибольшим числом фильмов в топе: {top_country_name} — "
            f"{top_country_count} {plural_films(top_country_count)}"
        ),
        (
            f"Фильмов в {decade}-е годы: {decade_count} "
            f"(средний рейтинг: {decade_ratings[decade]:.3f}); "
            f"самый урожайный год — {year} "
            f"({year_count} {plural_films(year_count)})"
        ),
        (
            f"Сравнение стран — США: {usa['count']} {plural_films(usa['count'])}, "
            f"средний рейтинг {usa['average_rating']:.3f}; "
            f"СССР: {ussr['count']} {plural_films(ussr['count'])}, "
            f"средний рейтинг {ussr['average_rating']:.3f}"
        ),
        (
            f"Средний возраст фильма в {current_year} году: "
            f"{age:.1f} года"
        ),
    ]


def numpy_block(rows: list[dict]) -> dict:
    """Готовит массивы NumPy из данных CSV."""
    ratings = np.array(
        [float(row["rating_ball"]) for row in rows], dtype=float
    )
    above_average = ratings[ratings > ratings.mean()]
    table = np.array(
        [[float(row["year"]), float(row["rating_ball"])] for row in rows],
        dtype=float,
    )
    return {
        "ratings": ratings,
        "ratings_shape": ratings.shape,
        "ratings_mean": float(ratings.mean()),
        "ratings_max": float(ratings.max()),
        "above_average_count": len(above_average),
        "table": table,
        "table_shape": table.shape,
        "table_head": table[:3, :2],
    }


def print_numpy_block(rows: list[dict]) -> None:
    """Печатает результаты небольшого блока NumPy."""
    block = numpy_block(rows)
    print("\n=== Блок NumPy ===")
    print("Размер массива рейтингов:", block["ratings_shape"])
    print(
        "Средний рейтинг:",
        round(block["ratings_mean"], 3),
        "| Максимальный рейтинг:",
        block["ratings_max"],
    )
    print("Рейтингов выше среднего:", block["above_average_count"])
    print("Размер таблицы [год, рейтинг]:", block["table_shape"])
    print("Первые 3 строки и 2 столбца таблицы:")
    print(block["table_head"])


def write_answers(
    lines: list[str], path: str | Path = DEFAULT_ANSWERS_PATH
) -> Path:
    """Записывает ответы в текстовый файл и возвращает путь к нему."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def main(
    csv_path: str | Path = DEFAULT_CSV_PATH,
    answers_path: str | Path = DEFAULT_ANSWERS_PATH,
    current_year: int = CURRENT_YEAR,
) -> list[str]:
    """Запускает анализ, печатает результаты и сохраняет answers.txt."""
    rows = load_rows(csv_path)
    answers = build_answers(rows, current_year=current_year)

    print("=== Результаты анализа ===")
    for line in answers:
        print(line)

    print_numpy_block(rows)

    saved_path = write_answers(answers, answers_path)
    print(f"\nОтветы сохранены: {saved_path}")
    return answers


if __name__ == "__main__":
    main()
