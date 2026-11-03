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

    def parse_rating(row: dict[str, str]):
        try:
            return float(row.get("Rating", 0))
        except ValueError:
            return None

    # cleans and parse data into a list of tuples: (rating, album_name)
    processed_data = []
    for row in data:
        if "Album" in row:
            rating = parse_rating(row)
            if rating is not None:
                processed_data.append((rating, row["Album"]))

    # sorts primarily by rating, and secondarily by album name alphabetically
    processed_data.sort(key=lambda x: (x[0], x[1]))

    target_float = float(target)

    # binary search to find the first occurrence of the target rating
    def find_left_bound(arr: list[tuple[float, str]], val: float) -> int:
        low, high = 0, len(arr)
        while low < high:
            mid = (low + high) // 2
            if arr[mid][0] >= val:
                high = mid
            else:
                low = mid + 1
        return low

    # binary search to find the first element greater than the target rating
    def find_right_bound(arr: list[tuple[float, str]], val: float) -> int:
        low, high = 0, len(arr)
        while low < high:
            mid = (low + high) // 2
            if arr[mid][0] > val:
                high = mid
            else:
                low = mid + 1
        return low

    # extracts the slice of matching elements
    start_idx = find_left_bound(processed_data, target_float)
    end_idx = find_right_bound(processed_data, target_float)

    # Return only the album names within the target range
    return [processed_data[i][1] for i in range(start_idx, end_idx)]
