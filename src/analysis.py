from pathlib import Path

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


def main():
    project = Path(__file__).resolve().parent.parent
    rows = load_data(str(project / "data" / "source.csv"))
    genres = prices_by_genre(rows)
    genre_counts = count_by_category(rows, "Primary_Genre")
    best_genre = max(genres, key=genres.get)

    print(f"Строк в файле (без заголовка): {len(rows)}")
    print(f"Средняя указанная цена: {mean_price(rows):.2f} USD")
    print(f"Жанр с максимальной средней ценой: {best_genre} ({genres[best_genre]:.2f} USD, {genre_counts[best_genre]} игр)")
    for genre in sorted(genres, key=genres.get, reverse=True):
        print(f"{genre}: {genres[genre]:.2f}; {genre_counts[genre]}")

if __name__ == "__main__":
    main()
