import dataLoader
import findRated
import artistAverage
import artistRatings


def generate_summary_report(
        csv_data: list[dict[str, str]],
        artist_index: dict[str, list[dict[str, str]]],
        target_artist: str,
        target_rating: int,
) -> str:
    """Generates a structured summary report for an artist and rating query."""
    avg_rating = artistAverage.artist_average(artist_index, artist=target_artist)
    artist_releases = artistRatings.artist_ratings(artist_index, artist=target_artist)
    artist_tier = artistAverage.classify_artist(avg_rating, len(artist_releases))
    matching_albums = findRated.albums_rated(csv_data, target=target_rating)

    report_lines = [
        "==================================================",
        f"AOTY REPORT: {target_artist.upper()}",
        "==================================================",
        f"Average Rating (All Releases) : {avg_rating:.1f} / 10.0",
        f"Number of Eligible Albums        : {len(artist_releases)}",
        f"Rule-Based Tier               : {artist_tier}",
        "--------------------------------------------------",
        "Eligible Discography:",
    ]

    if not artist_releases:
        report_lines.append("  * No eligible studio albums found.")
    else:
        for item in artist_releases:
            report_lines.append(
                f"  * {item['Artist']} - {item['Album']} (Rating: {item['Rating']})"
            )

    report_lines.extend(
        [
            "--------------------------------------------------",
            f"Albums Matching Rating {target_rating} ({len(matching_albums)} found):",
        ]
    )

    if not matching_albums:
        report_lines.append(f"  * No albums found with rating {target_rating}.")
    else:
        for entry in matching_albums[:10]:  # Show top 10 matches to keep report readable
            report_lines.append(f"  * {entry}")
        if len(matching_albums) > 10:
            report_lines.append(f"  ... and {len(matching_albums) - 10} more.")

    report_lines.append("==================================================")
    return "\n".join(report_lines)


def main() -> None:
    csv_path = "aoty.csv"
    csv_data = dataLoader.data_loader(csv_path)

    if not csv_data:
        print("Exiting: No data loaded.")
        return

    artist_index = dataLoader.build_artist_index(csv_data)

    target_artist = "Invent Animate"
    target_rating = 80

    report = generate_summary_report(
        csv_data=csv_data,
        artist_index=artist_index,
        target_artist=target_artist,
        target_rating=target_rating,
    )
    print(report)


if __name__ == "__main__":
    main()
