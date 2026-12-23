"""Загрузка и первичная подготовка данных Kinopoisk TOP250."""

from __future__ import annotations

import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CSV_PATH = PROJECT_ROOT / "data" / "source.csv"


def parse_row(raw: dict[str, str]) -> dict:
    """Преобразует строку CSV в словарь с нужными типами."""
    return {
        "rating": int(raw["rating"]),
        "movie": raw["movie"].strip(),
        "year": int(raw["year"]),
        "country": raw["country"].strip(),
        "rating_ball": float(raw["rating_ball"]),
    }


def load_rows(csv_path: str | Path = DEFAULT_CSV_PATH) -> list[dict]:
    """Читает CSV и возвращает список словарей по фильмам."""
    path = Path(csv_path)
    rows: list[dict] = []
    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for raw in reader:
            movie = (raw.get("movie") or "").strip()
            if not movie:
                continue
            rows.append(parse_row(raw))
    return rows


if __name__ == "__main__":
    loaded = load_rows()
    print(f"Загружено строк: {len(loaded)}")
