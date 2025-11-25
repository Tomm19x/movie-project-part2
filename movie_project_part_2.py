import json
import statistics
import random
from movie_storage import (get_movies, add_movie, remove_movie, update_rating,
                           update_year, validate_movies_list, is_valid_rating,
                           is_valid_year, check_movie_title, check_one_movie_dictionary)

def main_menu():
    """
    Displays the main menu and returns the user's choice.

    Returns:
        str: The selected menu number.
    """
    print("********** My Movie Database **********")
    print("Menu:")
    print("0. Exit")
    print("1. List movies")
    print("2. Add movie")
    print("3. Delete movie")
    print("4. Update movie rating")
    print("5. Update movie release year")
    print("6. Stats")
    print("7. Search movie")
    print("8. One random movie")
    print("9. Movies sorted by rating")
    print("10. Movies sorted by release year")
    choice = input("Your choice: ")
    print("")
    return choice

# `The rating_and_name_of_movies` function prints out the number of movies in the `movies`- directionary
def list_movies(movies):
    """
    Prints all movies with their release date and rating.

    Args:
        movies (list): The list of movie dictionaries.
    """
    print(f"There are {len(movies)} in the dictionary.\n")
    # Alle Filme mit Titel, Erscheinungsjahr und Bewertung auflisten
    for movie in movies:
        print(f"******* {movie['title']} *******\n release year: {movie['release_date']}\n rating: {movie['rating']}\n\n")

def add_new_movie(movies):
    """
    Adds a new movie by asking user for input.

    Args:
        movies (list): The list of movie dictionaries.
    """
    while True:
        #Saves the input data in a dictionary that gets appended in multiple steps
        new_movie = {}
        # Get the movie title
        new_movie_title = str(input("Enter the movie title or type in 'exit' to get to the main menu. ")).strip()
        if new_movie_title == "exit":
            break
        elif check_movie_title(new_movie_title, movies) is True:  # Duplikatprüfung
            print(f"The movie '{new_movie_title}' already exists in the list.")
        else:
            new_movie["title"] = new_movie_title

        new_movie_rating = get_rating()
        if new_movie_rating == "exit":
            break
        elif is_valid_rating(new_movie_rating):
            new_movie["rating"] = float(new_movie_rating)

        new_movie_year = get_year()
        if new_movie_year == "exit":
            break
        elif is_valid_year(new_movie_year):
            new_movie["release_date"] = int(new_movie_year)
            add_movie(new_movie, movies)
            print("The movie was successfully added.")
            print("")

def delete_movie(movies):
    """
    Deletes a movie based on user input title.

    Args:
        movies (list): The list of movie dictionaries.
    """
    want_to_stay = True
    while want_to_stay is True:
        # ask user which movie he wants to delete
        deleted_movie = str(input("Which movie do you want to delete? Otherwise type in `exit` to get to the main menu. "))
        if deleted_movie.lower() == "exit":
            want_to_stay = False
        elif remove_movie(deleted_movie, movies) is True:
             print(f"The movie {deleted_movie} was successfully deleted")
        else:
            print(f"The movie '{deleted_movie}' could not get found.")

def update_movie_rating(movies):
    """
    Updating the rating of a movie which is already in the database

    :Args
        movies (list): The list of movie dictionaries.
    """
    while True:
        updated_movie = str(input("Which movie do you want to update? Otherwise type in `exit` to get to the main menu. ")).strip()
        if updated_movie.lower() == "exit":
            print("Returning to main menu...")
            break
        elif check_movie_title(updated_movie, movies):
            new_rating = get_rating()
            if new_rating == "exit":
                break
            elif is_valid_rating(new_rating):
                update_rating(updated_movie, new_rating, movies)
                print(f"The rating of the movie {updated_movie} was successfully updated")
        else:
            print("Movie not found. Please try again.")

def update_movie_year(movies):
    """
    Updating the release date of a movie which is already in the database

    :Args
        movies (list): The list of movie dictionaries.
    """
    while True:
        updated_movie = str(input("Which movie do you want to update? Otherwise type in `exit` to get to the main menu. ")).strip()
        if updated_movie.lower() == "exit":
            print("Returning to main menu...")
            break
        elif check_movie_title(updated_movie, movies):
            new_year = get_year()
            if new_year == "exit":
                break
            elif is_valid_year(new_year):
                update_year(updated_movie, new_year, movies)
                print(f"The release date of the movie {updated_movie} was successfully updated")

        else:
            print("Movie not found. Please try again.")

def stats(movies):
    """
    Printing statistics of the movies in the database (average rating, median, best movie)
    :Args
        movies (list): The list of movie dictionaries.
    """
    ratings = [movie["rating"] for movie in movies]
    average_rating = sum(ratings) / len(ratings)
    median_rating = statistics.median(ratings)
    best_movie = max(movies, key=lambda movie: movie["rating"])
    print("**********++++ Stats ++++**********")
    print(f"The average rating is: {round(average_rating, 2)}.")
    print(f"The median is: {round(median_rating, 2)}.")
    print(f"The best movie is: {best_movie["title"]} with a rating of {best_movie["rating"]} points.")
    print("")

def random_movie(movies):
    """
    Shows a random movie from the list.

    Args:
        movies (list): The list of movie dictionaries.
    """
    movie_name_list = [movie["title"] for movie in movies]
    random_movie = random.choice(movie_name_list)
    print(f"One random movie: {random_movie}")
    print("")

def search_movie(movies):
    """Searches for a movie in the movie list (case insensitive)."""
    if not validate_movies_list(movies):  # Sicherstellen, dass `movies` eine gültige Liste ist
        return "Error. The system could not call up the dictionary"

    while True:
        movie_title = input(
            "Which movie are you looking for?\nOtherwise type 'exit' to return to the main menu: ").strip()
        if movie_title.lower() == "exit":
            return None
        for movie in movies:
            if movie["title"].lower() == movie_title.lower():
                print("")
                print(f"The movie '{movie['title']}' is available!")
                print(f"Release year: {movie['release_date']}")
                print(f" Rating: {movie['rating']}")
                print("")
                return None
        print(f"The movie '{movie_title}' is not available.")

def movies_sort_by_value(movies, value):
    """
    Shows the movie(s) with the highest rating.

    Args:
        movies (list): The list of movie dictionaries.
    """
    """Sorting the movies by rating."""
    if validate_movies_list(movies):
        sorted_movies = sorted(movies, key=lambda movie: movie[value], reverse=True)
        print(f"The movie dictionary sorted by the {value}:")
        for movie in sorted_movies:
            print(f"{movie['title']}, Rating: {movie['rating']}, Release year: {movie['release_date']},")
    else:
        print("Could not call up the dictionary")

def get_rating():
    while True:
        rating = input("Rate the movie from 0.0 to 10.0. Otherwise type `exit` to return to the main menu. ").strip()
        if is_valid_rating(rating):
            return rating
        elif rating == "exit":
            return "exit"
        else:
            print("Invalid input. Please try again.")

def get_year():
    """

    :return:
        year: an integer value that got checked by another function
        to avoid value issues when adding sth to the database
    """
    while True:
        year = input("Enter the release year or type in 'exit' to get to the main menu. ").strip()
        if is_valid_year(year):
            return year
        elif year == "exit":
            return "exit"
        else:
            print("Invalid input. Please try again.")

def main():
    """
    movie_project_part_2.py

    A procedural movie management program that works with a JSON file.

    Functions:
    - Loads and saves movies as a list of dictionaries.
    - Displays all movies, sorted by rating or release year.
    - Adds new movies with input validation for title, rating, and year.
    - Updates the rating or release year of existing movies.
    - Shows basic statistics (e.g., average rating).
    - Filters and displays top-rated movies based on a minimum rating.
    - Deletes movies from the list.

    Uses the helper module `movie_storage.py` for file operations and data manipulation.

    """
    # defining a variable that become False when the user types `9` in the main menu
    while True:
        movies = get_movies()
        # print output for the user
        menu_number = main_menu()
        # menu point number 0 stops the whiile loop of the menu-function and end the program
        if menu_number == "0":
            print("Bye")
            still_running = False
        elif menu_number == "1":
            list_movies(movies)
        elif menu_number == "2":
            add_new_movie(movies)
        elif menu_number == "3":
            delete_movie(movies)
        elif menu_number == "4":
            update_movie_rating(movies)
        elif menu_number == "5":
            update_movie_year(movies)
        elif menu_number == "6":
            stats(movies)
        elif menu_number == "7":
            search_movie(movies)
        elif menu_number == "8":
            random_movie(movies)
        elif menu_number == "9":
            movies_sort_by_value(movies, "rating")
        elif menu_number == "10":
            movies_sort_by_value(movies, "release_date")
        # User types in something that is not a number from 1-9 and gets asked if he wants to leave to program
        else:
            want_to_exit = input("Invalid input\nDo you want to exit the program? Type in `yes` ")
            if want_to_exit == "yes":
                break

if __name__ == "__main__":
    main()