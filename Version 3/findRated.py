def albums_rated(data: list[dict[str, str]], target: int) -> list[str]:
    """
    A function to list all albums, EPs, singles, etc. that are rated the target rating.

    Args:
        data: the list of data to calculate the average rating for.
        target: the target rating.

    Returns:
        A list of strings containing every album that matches the target rating.
    """
    if not (0 <= target <= 100):
        raise ValueError("Target invalid; must be between 0 and 100")

    def matches_target(row: dict[str, str]) -> bool:
        try:
            return float(row.get("Rating", 0)) == float(target)
        except ValueError:
            return False

    return [row["Album"] for row in data if "Album" in row and matches_target(row)]
