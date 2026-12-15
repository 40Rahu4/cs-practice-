from pathlib import Path

from load_data import load_data


def main():
    project = Path(__file__).resolve().parent.parent
    rows = load_data(str(project / "data" / "source.csv"))
    print(f"Строк в файле (без заголовка): {len(rows)}")

if __name__ == "__main__":
    main()
