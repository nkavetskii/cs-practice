"""Построение графиков по датасету Kinopoisk TOP250."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from analysis import average_rating_by_decade, count_by_country
from load_data import DEFAULT_CSV_PATH, load_rows

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CHARTS_DIR = PROJECT_ROOT / "charts"


def _save_figure(fig: plt.Figure, output_path: Path) -> Path:
    """Сохраняет график в PNG и закрывает его."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    return output_path


def plot_rating_by_decade(
    rows: list[dict], output_dir: str | Path = DEFAULT_CHARTS_DIR
) -> Path:
    """Линейный график среднего рейтинга по десятилетиям."""
    averages = average_rating_by_decade(rows)
    decades = [f"{decade}-е" for decade in averages]
    values = list(averages.values())

    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.plot(decades, values, marker="o")
    ax.set_title("Средний рейтинг фильмов по десятилетиям")
    ax.set_xlabel("Десятилетие")
    ax.set_ylabel("Средний рейтинг (из 10)")
    ax.grid(True, alpha=0.3)
    return _save_figure(fig, Path(output_dir) / "rating_by_decade.png")


def plot_films_by_country(
    rows: list[dict],
    output_dir: str | Path = DEFAULT_CHARTS_DIR,
    top_n: int = 10,
) -> Path:
    """Столбчатая диаграмма топ-10 стран по числу фильмов."""
    counts = count_by_country(rows)
    top = sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:top_n]
    countries = [country for country, _ in top]
    values = [count for _, count in top]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(countries, values)
    ax.bar_label(bars, padding=3)
    ax.set_title("Число фильмов в топ-250 по странам (топ-10)")
    ax.set_xlabel("Страна")
    ax.set_ylabel("Число фильмов")
    ax.set_ylim(0, max(values) * 1.18)
    ax.grid(axis="y", alpha=0.3)
    ax.tick_params(axis="x", rotation=30)
    return _save_figure(fig, Path(output_dir) / "films_by_country.png")


def plot_rating_histogram(
    rows: list[dict], output_dir: str | Path = DEFAULT_CHARTS_DIR
) -> Path:
    """Гистограмма распределения рейтингов фильмов."""
    ratings = np.array([float(row["rating_ball"]) for row in rows])

    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.hist(ratings, bins=10, edgecolor="white")
    ax.axvline(
        ratings.mean(),
        color="darkred",
        linestyle="--",
        label=f"Среднее: {ratings.mean():.3f}",
    )
    ax.set_title("Распределение рейтингов фильмов в топ-250")
    ax.set_xlabel("Рейтинг (из 10)")
    ax.set_ylabel("Число фильмов")
    ax.grid(axis="y", alpha=0.3)
    ax.legend()
    return _save_figure(fig, Path(output_dir) / "rating_histogram.png")


def plot_year_vs_rating(
    rows: list[dict], output_dir: str | Path = DEFAULT_CHARTS_DIR
) -> Path:
    """Диаграмма рассеяния: год выпуска и рейтинг фильма."""
    years = np.array([int(row["year"]) for row in rows])
    ratings = np.array([float(row["rating_ball"]) for row in rows])

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(years, ratings, s=45, alpha=0.7)
    ax.set_title("Связь года выпуска и рейтинга фильма")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Рейтинг (из 10)")
    ax.grid(True, alpha=0.3)
    return _save_figure(fig, Path(output_dir) / "year_vs_rating.png")


def build_charts(
    rows: list[dict], output_dir: str | Path = DEFAULT_CHARTS_DIR
) -> list[Path]:
    """Строит все четыре графика проекта."""
    output_path = Path(output_dir)
    return [
        plot_rating_by_decade(rows, output_path),
        plot_films_by_country(rows, output_path),
        plot_rating_histogram(rows, output_path),
        plot_year_vs_rating(rows, output_path),
    ]


def main() -> list[Path]:
    """Загружает данные и сохраняет все графики."""
    rows = load_rows(DEFAULT_CSV_PATH)
    paths = build_charts(rows)
    for path in paths:
        print(f"График сохранён: {path}")
    return paths


if __name__ == "__main__":
    main()
