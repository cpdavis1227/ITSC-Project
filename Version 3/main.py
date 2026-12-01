from pathlib import Path
import dataLoader
import findRated
import artistAverage

def main():
    """
    A simple program that finds the average rating for an artist based on a csv file,
    as well as finding all albums that match a target rating.

    Args:
        None

    Returns:
        None
    """
    # loads data from aoty.csv
    csv_path = Path("aoty.csv")
    csv_data = dataLoader.data_loader(csv_path)

    # sets target artist & album
    target_artist = "Porter Robinson"
    target_rating = 100

    # stores the average rating from artistAveragy.py
    avg_rating = artistAverage.artist_average(csv_data, artist=target_artist)

    # stores all albums rated target_rating from findRated.py
    find_rated_results = findRated.albums_rated(csv_data, target=target_rating)

    # prints the results
    print(f"Albums matching target rating: {find_rated_results}")
    print(f"The average rating for {target_artist} is {avg_rating:.2f}")


if __name__ == "__main__":
    main()
