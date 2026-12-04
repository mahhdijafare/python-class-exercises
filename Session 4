watchlist = []

while True:
    print("\n===== Movie Watchlist System =====")
    print("1. Add New Movie")
    print("2. Delete Movie")
    print("3. Sort Movie List")
    print("4. Display All Movies")
    print("5. Quit Program")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter movie title: ")
        year = int(input("Enter movie release year: "))
        rating = float(input("Enter movie score: "))

        movie = (name, year, rating)
        watchlist.append(movie)

        print("New movie saved successfully!")

    elif choice == "2":
        name = input("Enter the title of the movie to delete: ")

        found = False

        for movie in watchlist:
            if movie[0].lower() == name.lower():
                watchlist.remove(movie)
                found = True
                print("Movie deleted successfully!")
                break

        if not found:
            print("Sorry! This movie does not exist.")

    elif choice == "3":
        watchlist.sort(key=lambda movie: movie[0].lower())
        print("Movie list sorted successfully!")

    elif choice == "4":
        if not watchlist:
            print("There are no movies in your list!")
        else:
            print("\n===== Movie Collection =====")

            for movie in watchlist:
                print(f"Movie Title: {movie[0]}")
                print(f"Release Year: {movie[1]}")
                print(f"Movie Score: {movie[2]}")
                print("----------------------")

    elif choice == "5":
        print("Program closed. See you!")
        break

    else:
        print("Wrong choice! Please try again.")
