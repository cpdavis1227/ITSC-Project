EXCLUDED_TYPES = {"Live", "Single", "Compilation", "Reissue"}


def _is_valid_rating(rating_str: str) -> bool:
    # checks whether a rating string can be converted to a float.
    try:
        float(rating_str)
        return True
    except ValueError:
        return False


def artist_ratings(
        artist_index: dict[str, list[dict[str, str]]], artist: str
) -> list[dict[str, str]]:
    """
    finds all rated studio albums for an artist, excluding live albums,
    compilations, singles, and reissues.

    args:
        artist_index: (dict[str, list[dict[str, str]]])
        artist: str, artist to take average of

    returns:
        list[dict[str, str]]
    """
    target_artist = artist.strip().lower()
    rows = artist_index.get(target_artist, [])

    return [
        {
            "Artist": row.get("Artist", ""),
            "Album": row.get("Album", ""),
            "Rating": row.get("Rating", ""),
        }
        for row in rows
        if row.get("Type", "").strip() not in EXCLUDED_TYPES
           and _is_valid_rating(row.get("Rating", "").strip())
    ]
