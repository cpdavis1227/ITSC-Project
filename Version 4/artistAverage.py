def artist_average(
    artist_index: dict[str, list[dict[str, str]]], artist: str
) -> float:
    """
    Calculates the average rating for a given artist across their discography,
    truncated to one decimal place on a 10-point scale.
    """
    target_artist = artist.strip().lower()
    rows = artist_index.get(target_artist, [])

    total_rating = 0.0
    album_count = 0

    for row in rows:
        try:
            total_rating += float(row.get("Rating", ""))
            album_count += 1
        except ValueError:
            continue

    if album_count == 0:
        return 0.0

    return int(total_rating / album_count) / 10


def classify_artist(avg_rating: float, eligible_album_count: int) -> str:
    """
    Rule-based decision logic that assigns a reception tier based on
    average score (0.0 - 10.0 scale) and eligible studio album count.
    """
    if eligible_album_count == 0:
        return "Unrated / Insufficient Data"
    if avg_rating >= 8.5 and eligible_album_count >= 3:
        return "Phenomenal Discography"
    if avg_rating >= 7.5:
        return "Great Ratings"
    if avg_rating >= 6.0:
        return "Good Ratings"
    return "Bad Ratings"
