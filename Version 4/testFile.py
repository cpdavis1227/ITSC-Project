import math
import dataLoader
import artistAverage
import artistRatings
import findRated
import main


def test_system() -> None:
    mock_data = [
        {"Artist": "Invent Animate", "Album": "Greyview", "Rating": "82", "Type": "LP"},
        {"Artist": "invent animate ", "Album": "Heavener", "Rating": "88", "Type": "Album"},
        {"Artist": "Invent Animate", "Album": "Stillworld", "Rating": "85", "Type": "LP"},
        {"Artist": "Invent Animate", "Album": "Heavener (Live)", "Rating": "90", "Type": "Live"},
        {"Artist": "Invent Animate", "Album": "Corrupt Row", "Rating": "N/A", "Type": "LP"},
        {"Artist": "Porter Robinson", "Album": "Nurture", "Rating": "82", "Type": "LP"},
    ]

    # 1. Test Refactored Index Structure
    index = dataLoader.build_artist_index(mock_data)
    assert "invent animate" in index
    assert len(index["invent animate"]) == 5

    # 2. Test Filtered Artist Ratings (excludes Live and N/A ratings)
    releases = artistRatings.artist_ratings(index, "  INVENT ANIMATE")
    assert len(releases) == 3, f"Expected 3 studio albums, got {len(releases)}"
    assert all(r["Album"] != "Heavener (Live)" for r in releases)

    # 3. Test Artist Average Calculation
    # (82 + 88 + 85 + 90) / 4 = 86.25 -> int(86.25) / 10 = 8.6
    avg = artistAverage.artist_average(index, "Invent Animate")
    assert math.isclose(avg, 8.6), f"Expected 8.6, got {avg}"

    # 4. Test Rule-Based Classification Logic & Edge Cases
    assert artistAverage.classify_artist(8.6, 3) == "Phenomenal Discography"
    assert artistAverage.classify_artist(8.6, 2) == "Great Ratings"
    assert artistAverage.classify_artist(6.5, 1) == "Good Ratings"
    assert artistAverage.classify_artist(0.0, 0) == "Unrated / Insufficient Data"

    # 5. Test Binary Search & Target Rating Validation
    rated_82 = findRated.albums_rated(mock_data, 82)
    assert rated_82 == ["Invent Animate - Greyview", "Porter Robinson - Nurture"]

    try:
        findRated.albums_rated(mock_data, 105)
        assert False, "Expected ValueError for target rating > 100"
    except ValueError:
        pass

    # 6. Test Unknown Artist & Report Generation
    assert artistAverage.artist_average(index, "Unknown Artist") == 0.0
    assert artistRatings.artist_ratings(index, "Unknown Artist") == []
    report = main.generate_summary_report(mock_data, index, "Invent Animate", 82)
    assert "Phenomenal Discography" in report
    assert "Greyview" in report

    print("All assertions passed successfully!")


if __name__ == "__main__":
    test_system()
