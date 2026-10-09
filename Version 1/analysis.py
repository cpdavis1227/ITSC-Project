import csv
from pathlib import Path


def data_loader(filepath: Path) -> list[dict[str, str]]:
    album_data = []
    with filepath.open() as f:
        csv_reader = csv.DictReader(f, delimiter=",")
        for row in csv_reader:
            album_data.append(row)
    return album_data

def albums_rated(data: list[dict[str, str]], target: int):
    rated_albums = []
    short_target = target / 10

    if short_target < 0 or short_target > 10:
        return "Target invalid; must be between 0 and 10"

    for row in data:
        album_name = row["albums"]
        try:
            rating = float(row["ratings"])
        except (ValueError, KeyError):
            continue

        if rating == short_target:
            rated_albums.append(album_name)

    return rated_albums


def main():
    csv_data = data_loader(Path("aoty.csv"))

    results = albums_rated(csv_data, target=10)

    print(results)

if __name__ == "__main__":
    main()