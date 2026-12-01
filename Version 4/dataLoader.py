import pandas as pd

def data_loader(filepath: str) -> list[dict[str, str]]:
    """
    Loads and cleans data from a CSV file using pandas.

    Args:
        filepath: Path to the CSV file to be loaded.

    Returns:
        A list of dictionaries representing each row of the CSV.
    """
    try:
        df = pd.read_csv(
            filepath,
            encoding="utf-8-sig",
            dtype=str,
            keep_default_na=False,
        )
        df.columns = df.columns.str.strip()
        df = df.apply(lambda col: col.str.strip())
        return df.to_dict(orient="records")

    except FileNotFoundError:
        print(f"Error: The file '{filepath}' does not exist.")
        return []
    except Exception as exc:
        print(f"Error loading '{filepath}': {exc}")
        return []


def build_artist_index(
        data: list[dict[str, str]],
) -> dict[str, list[dict[str, str]]]:
    """
    refactors flat row data into a hash map keyed by artist name
    for O(1) average-case artist lookups.

    args:
        data: the whole chunk of data just loaded

    returns:
        index: keyed hash map
    """
    index = {}
    for row in data:
        artist_key = row.get("Artist", "").strip().lower()
        if artist_key:
            index.setdefault(artist_key, []).append(row)
    return index
