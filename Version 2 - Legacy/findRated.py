def albums_rated(data: list[dict[str, str]], target: int) -> list | str:
    if not (0 <= target <= 100):
        return "Target invalid; must be between 0 and 100"

    def matches_target(row: dict[str, str]) -> bool:
        try:
            return float(row.get("Rating", 0)) == float(target)
        except ValueError:
            return False

    return [row["Album"] for row in data if "Album" in row and matches_target(row)]