"""Анализ датасета Kinopoisk TOP250."""

from __future__ import annotations

from collections import Counter, defaultdict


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


CURRENT_YEAR = 2026


def film_age(year: int, current_year: int = CURRENT_YEAR) -> int:
    """Возраст фильма: вычисляется как current_year - год выпуска."""
    return current_year - year


def average_age(rows: list[dict], current_year: int = CURRENT_YEAR) -> float:
    """Средний возраст фильмов в топе на указанный год."""
    if not rows:
        return 0.0
    ages = [film_age(int(row["year"]), current_year) for row in rows]
    return sum(ages) / len(ages)
