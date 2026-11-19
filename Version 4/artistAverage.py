def artist_average(data: list[dict[str, str]], artist: str) -> float:
    """
    A function that returns the average rating for a given artist.

    Args:
        data: the list of data to calculate the average rating for, from aoty.csv.
        artist: the artist to calculate the average rating for, from aoty.csv.

    Returns:
        the average rating for a given artist across all of their discography.
    """
    total_rating = 0.0
    album_count = 0

    target_artist = artist.strip().lower()

    for row in data:
        row_artist = row.get("Artist")

        if row_artist and row_artist.strip().lower() == target_artist:
            try:
                total_rating += float(row.get("Rating", 0))
                album_count += 1
            except ValueError:
                continue

    return int(total_rating / album_count if album_count > 0 else 0.0) / 10
