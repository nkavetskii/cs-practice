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
