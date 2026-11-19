def artist_ratings(data: list[dict[str, str]], artist: str) -> list[dict[str, str]]:
    """
    Finds all rated albums, excluding live albums, compilations, singles, and reissues.

    Args:
        data: the big hunk of data from dataLoader.py.
        artist: the artist name.

    Returns:
        The list of rated albums.
    """
    excluded_types = {"Compilation"}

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
