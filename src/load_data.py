import csv


def load_data(filename: str) -> list[dict]:
    rows = []
    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["Price_USD"] = float(row["Price_USD"])
            row["Discount_Pct"] = int(row["Discount_Pct"])
            row["Review_Score_Pct"] = int(row["Review_Score_Pct"])
            row["Total_Reviews"] = int(row["Total_Reviews"])

            # Обычно дата записана как YYYY-MM-DD, но есть и April 2026.
            date = row["Release_Date"]
            if date[:4].isdigit():
                row["Year"] = int(date[:4])
            elif date[-4:].isdigit():
                row["Year"] = int(date[-4:])
            else:
                row["Year"] = None

            rows.append(row)
    return rows
