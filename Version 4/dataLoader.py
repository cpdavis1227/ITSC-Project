import csv
from pathlib import Path

def data_loader(filepath: Path) -> list[dict[str, str]]:
    """
    A function that loads and stores data from aoty.csv to be used in other functions.

    Args:
        filepath: Path to the file to be loaded.

    Returns:
        album_data: A list of dictionaries from each row of the csv.
    """
    album_data = []
    try:
        with filepath.open(encoding="utf-8-sig") as f:
            csv_reader = csv.DictReader(f, delimiter=",")
            if csv_reader.fieldnames:
                csv_reader.fieldnames = [field.strip() for field in csv_reader.fieldnames]

            for row in csv_reader:
                cleaned_row = {k: (v.strip() if v else "") for k, v in row.items()}
                album_data.append(cleaned_row)

    except FileNotFoundError:
        print(f"Error: The file '{filepath}' does not exist.")

    return album_data

