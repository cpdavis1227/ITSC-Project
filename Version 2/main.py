import dataLoader
import findRated

def main():
    csv_path = dataLoader.Path("aoty.csv")
    csv_data = dataLoader.data_loader(csv_path)

    results = findRated.albums_rated(csv_data, target=100)

    print(f"Albums matching target rating: {results}")

if __name__ == "__main__":
    main()
