EXCLUDED_TYPES = {"Live", "Single", "Compilation", "Reissue"}


def binary_search_bounds(
    arr: list[tuple[float, str]], target: float, find_first: bool
) -> int:
    """Finds the lower or upper index boundary for a target rating."""
    low, high = 0, len(arr)

    while low < high:
        mid = (low + high) // 2
        if arr[mid][0] > target or (find_first and arr[mid][0] == target):
            high = mid
        else:
            low = mid + 1

    return low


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

    valid_releases: list[tuple[float, str]] = []
    for row in data:
        if row.get("Type", "").strip() in EXCLUDED_TYPES or "Album" not in row:
            continue

        try:
            rating = float(row.get("Rating", ""))
            artist = row.get("Artist", "Unknown Artist")
            valid_releases.append((rating, f"{artist} - {row['Album']}"))
        except ValueError:
            continue

    valid_releases.sort()

    target_float = float(target)
    start_idx = binary_search_bounds(valid_releases, target_float, find_first=True)
    end_idx = binary_search_bounds(valid_releases, target_float, find_first=False)

    return [valid_releases[i][1] for i in range(start_idx, end_idx)]

