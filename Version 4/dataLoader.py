
import pandas as pd

# refactored to use pandas rather than built in modules n such
def data_loader(filepath: str) -> list[dict[str, str]]:
    """
    Loads and stores data from a CSV file to be used in other functions.

    Args:
        filepath: Path to the file to be loaded.

    Returns:
        album_data: A list of dictionaries from each row of the CSV.
    """
    try:
        df = pd.read_csv(
            filepath,
            encoding="utf-8-sig", # csv is in utf 8 sig, code breaks without this
            dtype=str,
            keep_default_na=False,
        )
        df.columns = df.columns.str.strip()
        df = df.apply(lambda col: col.str.strip())

        return df.to_dict(orient="records")

    except FileNotFoundError:
        print(f"Error: The file '{filepath}' does not exist.")
        return []
