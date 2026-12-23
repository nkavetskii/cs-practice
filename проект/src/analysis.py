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
