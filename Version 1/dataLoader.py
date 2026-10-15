import csv
from pathlib import Path

def data_loader(filepath: Path) -> list[dict[str, str]]:
    """
    parameters: filepath
    returns: list of dicts
    """
    album_data = []
    try:
        with filepath.open(encoding="utf-8") as f:
            csv_reader = csv.DictReader(f, delimiter=",")
            for row in csv_reader:
                album_data.append(row)
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' does not exist.")
    return album_data
