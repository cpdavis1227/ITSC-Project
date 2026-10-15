import csv
from pathlib import Path
from typing import Union

def data_loader(filepath: Path) -> list[dict[str, str]]:
    album_data = []
    try:
        with filepath.open(encoding="utf-8") as f:
            csv_reader = csv.DictReader(f, delimiter=",")
            for row in csv_reader:
                album_data.append(row)
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' does not exist.")
    return album_data


def albums_rated(data: list[dict[str, str]], target: int) -> Union[list[str], str]:
    if not (0 <= target <= 100):
        return "Target invalid; must be between 0 and 100"

    def matches_target(row: dict[str, str]) -> bool:
        try:
            return float(row.get("Rating", 0)) == float(target)
        except ValueError:
            return False

    return [row["Album"] for row in data if "Album" in row and matches_target(row)]


def main():
    csv_path = Path("aoty.csv")
    csv_data = data_loader(csv_path)

    if csv_data:
        results = albums_rated(csv_data, target=100)

        if isinstance(results, list) and not results:
            print(f"✔ File loaded successfully with {len(csv_data)} rows.")
            print(f"⚠ But no albums matched your target rating of {100}.")
            print(f"Sample row from your file: {csv_data[0]}")
        else:
            print(f"Albums matching target rating: {results}")
    else:
        print(f"⚠ Could not process data. Either '{csv_path.resolve()}' is missing, or the file is completely empty.")


if __name__ == "__main__":
    main()
