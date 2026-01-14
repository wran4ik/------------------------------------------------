
#############################################################################################################


serials_db = [ { "title": "Chronicles of the Galaxy", "genre": "Adventure", "seasons": 5, "rating": 8 }, { "title": "Mystery Island", "genre": "Fantasy", "seasons": 3, "rating": 9 }, { "title": "Epic Quest", "genre": "Fantasy", "seasons": 4, "rating": 7 }, { "title": "Crime Files", "genre": "Crime Drama", "seasons": 6, "rating": 5}, { "title": "Medical Miracles", "genre": "Medical Drama", "seasons": 2, "rating": 8 }, { "title": "Time Travelers", "genre": "Adventure", "seasons": 4, "rating": 8 }, { "title": "Comedy Central", "genre": "Comedy", "seasons": 7, "rating": 9 } ]

def display_show(show):
    print(f"Title: {show['title']}")
    print(f"Genre: {show['genre']}")
    print(f"Seasons: {show['seasons']}")
    print(f"Rating: {show['rating']}")
    print("-" * 40)


def search_by_genre(genre):
    genre = input("Enter the genre to search for: ").strip()

    found_shows = []

    for row in serials_db:
        if row["genre"].lower() == genre.lower():
            found_shows.append(row)

    if found_shows:
        print(f"\nFound {len(found_shows)} TV show(s) in the '{genre}' genre:\n")
        for show in found_shows:
            display_show(show)
    else:
        print(f"\nNo TV shows found in the '{genre}' genre.")


def search_by_rating(rating):
    try:
        rating = float(input("Enter the rating to search for: ").strip())

        found_shows = []
        for show in serials_db:
            if show["rating"] == rating:
                found_shows.append(show)

        if found_shows:
            print(f"\nFound {len(found_shows)} TV show(s) with rating {rating}:\n")
            for show in found_shows:
                display_show(show)
        else:
            print(f"\nNo TV shows found with rating {rating}.")
    except ValueError:
        print("Invalid rating. Please enter a number.")


def display_all_shows():
    print(f"\nAll TV shows in the database ({len(serials_db)} total):\n")
    for show in serials_db:
        display_show(show)


def main():
    while True:
        print("\n" + "=" * 50)
        print("TV SHOWS DATABASE")
        print("=" * 50)
        print("1. Search TV shows by genre")
        print("2. Search TV shows by rating")
        print("3. Display all TV shows")
        print("4. Exit")
        print("=" * 50)

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            search_by_genre(input("Press Enter to search TV shows by genre: "))
        elif choice == "2":
            search_by_rating(input("Press Enter to search TV shows by rating: "))
        elif choice == "3":
            display_all_shows()
        elif choice == "4":
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()


