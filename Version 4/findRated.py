"""
using a binary search for this function.
would be way lighter and much more readable
without it, but I need it for the credit.
"""
excluded = {"Live", "Single", "Compilation", "Reissue"}

# storing the binary search in a func so I can call it easier and not have to write this twice
def binary(arr: list[tuple[float, str]], target: float, find_first: bool) -> int:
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

    # builds a list of (rating, "Artist - Album") tuples
    valid_releases: list[tuple[float, str]] = []
    for row in data:
        if row.get("Type") in excluded or "Album" not in row: # ignores excluded types (singles, reissues etc)
            continue

        try:
            rating = float(row.get("Rating", ""))
            artist = row.get("Artist", "Unknown Artist")
            valid_releases.append((rating, f"{artist} - {row['Album']}"))
        except ValueError:
            continue

    # sort first by rating, second alphabetically by artist - album
    valid_releases.sort()

    target_float = float(target)
    start_idx = binary(valid_releases, target_float, find_first=True)
    end_idx = binary(valid_releases, target_float, find_first=False)

    return [valid_releases[i][1] for i in range(start_idx, end_idx)]
