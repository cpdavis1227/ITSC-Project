def artist_ratings(data: list[dict[str, str]], artist: str) -> list[dict[str, str]]:
    """
    Returns a list of dictionaries containing Artist, Album, and Rating
    for all releases matching the given artist (case-insensitive).

    args:

    returns:
        the list of dictionaries containing Artist, Album, and Rating
    """
    excluded_types = {"Live", "Compilation", "Reissue"}

    target_artist = artist.strip().lower()

    return [
        {
            "Artist": row.get("Artist", ""),
            "Album": row.get("Album", ""),
            "Rating": row.get("Rating", "") ,
        }
        for row in data
        if row.get("Artist", "").strip().lower() == target_artist
        and row.get("Type") not in excluded_types
    ]
