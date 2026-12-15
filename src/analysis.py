from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

from load_data import load_data


def mean_price(rows: list[dict]) -> float:
    total = 0.0
    for row in rows:
        total += row["Price_USD"]
    return total / len(rows)


def count_by_category(rows: list[dict], field: str) -> dict:
    counts = {}
    for row in rows:
        category = row[field]
        if category is None:
            continue
        if category not in counts:
            counts[category] = 0
        counts[category] += 1
    return counts


def prices_by_genre(rows: list[dict]) -> dict:
    totals = {}
    counts = count_by_category(rows, "Primary_Genre")
    for row in rows:
        genre = row["Primary_Genre"]
        if genre not in totals:
            totals[genre] = 0.0
        totals[genre] += row["Price_USD"]

    averages = {}
    for genre in totals:
        averages[genre] = totals[genre] / counts[genre]
    return averages


def rated_games(rows: list[dict]) -> list[dict]:
    # Нулевой рейтинг и отсутствие отзывов могут означать пропуск.
    result = []
    for row in rows:
        if row["Total_Reviews"] > 0 and row["Review_Score_Pct"] > 0:
            result.append(row)
    return result


def mean_rating(rows: list[dict]) -> float:
    total = 0.0
    for row in rows:
        total += row["Review_Score_Pct"]
    return total / len(rows)


def mean_positive_reviews(rows: list[dict]) -> float:
    total = 0.0
    for row in rows:
        # Процент уже округлён в источнике, поэтому это оценка.
        positive = row["Total_Reviews"] * row["Review_Score_Pct"] / 100
        total += positive
    return total / len(rows)


def numpy_report(rows: list[dict]) -> list[str]:
    values = np.array([row["Price_USD"] for row in rows])
    above_average = values[values > values.mean()]

    table = np.array([
        [row["Price_USD"], row["Discount_Pct"]] for row in rows
    ])

    return [
        "",
        "NumPy:",
        f"Форма массива цен: {values.shape}",
        f"Средняя цена: {values.mean():.2f} USD",
        f"Максимальная цена: {values.max():.2f} USD",
        f"Количество цен выше средней: {len(above_average)}",
        f"Форма таблицы (цена, скидка): {table.shape}",
        "Первые три строки таблицы:",
        str(table[:3, :2]),
    ]


def create_charts(rows: list[dict], rated: list[dict],
                  genres: dict, years: dict, charts: Path):
    charts.mkdir(exist_ok=True)

    # 1. Число игр из выборки по годам выпуска.
    sorted_years = sorted(years)
    counts = [years[year] for year in sorted_years]
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(sorted_years, counts, marker="o", markersize=4)
    ax.set_title("Количество игр из выборки по годам выпуска")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Количество игр")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(charts / "01_years.png", dpi=160)
    plt.close(fig)

    # 2. Средняя указанная цена по жанрам.
    categories = sorted(genres, key=genres.get, reverse=True)
    prices = [genres[genre] for genre in categories]
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.bar(categories, prices)
    ax.set_title("Средняя указанная цена по основным жанрам")
    ax.set_xlabel("Основной жанр")
    ax.set_ylabel("Средняя цена, USD")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", labelrotation=40)
    fig.tight_layout()
    fig.savefig(charts / "02_genres.png", dpi=160)
    plt.close(fig)

    # 3. Распределение цен всех 1000 игр, включая нулевые значения.
    values = np.array([row["Price_USD"] for row in rows])
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(values, bins=14, range=(0, 70))
    ax.set_title("Распределение указанных цен игр")
    ax.set_xlabel("Цена, USD")
    ax.set_ylabel("Количество игр")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(charts / "03_prices.png", dpi=160)
    plt.close(fig)

    # 4. Цена и процент положительных отзывов (без сомнительных нулей).
    table = np.array([
        [row["Price_USD"], row["Review_Score_Pct"]] for row in rated
    ])
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(table[:, 0], table[:, 1], s=15, alpha=0.4)
    ax.set_title("Цена и доля положительных отзывов")
    ax.set_xlabel("Цена, USD")
    ax.set_ylabel("Положительные отзывы, %")
    ax.set_ylim(0, 105)
    fig.tight_layout()
    fig.savefig(charts / "04_price_rating.png", dpi=160)
    plt.close(fig)


def main():
    project = Path(__file__).resolve().parent.parent
    rows = load_data(str(project / "data" / "source.csv"))
    genres = prices_by_genre(rows)
    genre_counts = count_by_category(rows, "Primary_Genre")
    years = count_by_category(rows, "Year")
    best_genre = max(genres, key=genres.get)
    best_year = max(years, key=years.get)

    rated = rated_games(rows)
    zero_price = [row for row in rated if row["Price_USD"] == 0]
    paid = [row for row in rated if row["Price_USD"] > 0]

    answers = [
        f"Строк в файле (без заголовка): {len(rows)}",
        f"Средняя указанная цена: {mean_price(rows):.2f} USD",
        f"Жанр с максимальной средней ценой: {best_genre} ({genres[best_genre]:.2f} USD, {genre_counts[best_genre]} игр)",
        f"Год выпуска с максимумом игр в выборке: {best_year} ({years[best_year]} игр)",
        f"Записей без года выпуска: {len(rows) - sum(years.values())}",
        f"Записей с нулевой ценой: {len([row for row in rows if row['Price_USD'] == 0])}",
        "",
        f"Игр с пригодными данными об отзывах: {len(rated)}",
        f"Исключено из анализа рейтингов: {len(rows) - len(rated)}",
        f"Средняя доля положительных отзывов при нулевой цене: {mean_rating(zero_price):.2f}% ({len(zero_price)} игр)",
        f"Средняя доля положительных отзывов при цене выше нуля: {mean_rating(paid):.2f}% ({len(paid)} игр)",
        f"Среднее оценочное число положительных отзывов: {mean_positive_reviews(rated):.2f} на игру",
        "",
        "Количество игр по годам выпуска:",
    ]

    for year in sorted(years):
        answers.append(f"{year}: {years[year]}")
    answers.append("")
    answers.append("Средняя цена по жанрам (USD; количество игр):")
    for genre in sorted(genres, key=genres.get, reverse=True):
        answers.append(f"{genre}: {genres[genre]:.2f}; {genre_counts[genre]}")

    answers.extend(numpy_report(rows))
    result = "\n".join(answers) + "\n"
    print(result)
    results = project / "results"
    results.mkdir(exist_ok=True)
    (results / "answers.txt").write_text(result, encoding="utf-8")
    create_charts(rows, rated, genres, years, project / "charts")


if __name__ == "__main__":
    main()
