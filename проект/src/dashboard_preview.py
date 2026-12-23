"""Локальный макет дашборда по данным Kinopoisk TOP250.

Скрипт нужен, чтобы проверить состав будущего дашборда в Yandex DataLens:
столбцы по странам, линия по десятилетиям, круговая диаграмма долей и
таблица с основными значениями. Итоговый дашборд публикуется в DataLens.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from analysis import (
    CURRENT_YEAR,
    average_age,
    average_rating,
    average_rating_by_decade,
    count_by_country,
    country_stats,
)
from load_data import DEFAULT_CSV_PATH, load_rows

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DASHBOARD_PATH = PROJECT_ROOT / "dashboard" / "dashboard.png"


def build_dashboard(rows: list[dict], output_path: str | Path) -> Path:
    """Строит локальный макет дашборда и сохраняет его в PNG."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    counts = count_by_country(rows)
    top_countries = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    top_10 = top_countries[:10]
    countries_10 = [country for country, _ in top_10]
    values_10 = [count for _, count in top_10]

    decade_values = average_rating_by_decade(rows)
    decade_labels = [f"{decade}-е" for decade in decade_values]
    decade_ratings = list(decade_values.values())

    top_5 = top_countries[:5]
    other_count = sum(count for _, count in top_countries[5:])
    pie_labels = [country for country, _ in top_5] + ["Другие"]
    pie_values = [count for _, count in top_5] + [other_count]

    stats = country_stats(rows)
    table_rows = []
    for country, _ in top_countries[:8]:
        table_rows.append(
            [
                country,
                str(stats[country]["count"]),
                f"{stats[country]['average_rating']:.3f}",
            ]
        )

    fig = plt.figure(figsize=(15, 10))
    grid = fig.add_gridspec(2, 2, hspace=0.6, wspace=0.25)
    fig.suptitle(
        "Дашборд: Kinopoisk TOP250 (локальный макет для Yandex DataLens)",
        fontsize=16,
        fontweight="bold",
    )
    fig.text(
        0.5,
        0.925,
        (
            f"Всего фильмов: {len(rows)} · средний рейтинг: "
            f"{average_rating(rows):.3f} · средний возраст на "
            f"{CURRENT_YEAR} год: {average_age(rows):.1f} года"
        ),
        ha="center",
        fontsize=11,
    )

    bar_ax = fig.add_subplot(grid[0, 0])
    bars = bar_ax.bar(countries_10, values_10)
    bar_ax.bar_label(bars, padding=3)
    bar_ax.set_title("Число фильмов по странам (топ-10)")
    bar_ax.set_xlabel("Страна")
    bar_ax.set_ylabel("Число фильмов")
    bar_ax.set_ylim(0, max(values_10) * 1.18)
    bar_ax.grid(axis="y", alpha=0.3)
    bar_ax.tick_params(axis="x", rotation=30)

    line_ax = fig.add_subplot(grid[0, 1])
    line_ax.plot(decade_labels, decade_ratings, marker="o")
    line_ax.set_title("Средний рейтинг по десятилетиям")
    line_ax.set_xlabel("Десятилетие")
    line_ax.set_ylabel("Средний рейтинг (из 10)")
    line_ax.grid(True, alpha=0.3)

    pie_ax = fig.add_subplot(grid[1, 0])
    pie_ax.pie(
        pie_values,
        labels=pie_labels,
        autopct="%1.1f%%",
        startangle=90,
        pctdistance=0.75,
    )
    pie_ax.set_title("Доли стран по числу фильмов")

    table_ax = fig.add_subplot(grid[1, 1])
    table_ax.axis("off")
    table_ax.set_title("Основные значения по странам (топ-8)")
    table = table_ax.table(
        cellText=table_rows,
        colLabels=["Страна", "Фильмов", "Средний рейтинг"],
        loc="center",
        cellLoc="center",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.6)

    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return output_path


def main() -> Path:
    """Строит локальный макет дашборда по source.csv."""
    rows = load_rows(DEFAULT_CSV_PATH)
    path = build_dashboard(rows, DEFAULT_DASHBOARD_PATH)
    print(f"Макет дашборда сохранён: {path}")
    return path


if __name__ == "__main__":
    main()
