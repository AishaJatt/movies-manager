
import os

import json

import random

movies = [
    {"title": "The Matrix", "year": 1999, "genre": "Sci-Fi", "rating": 8.7},
    {"title": "Interstellar", "year": 2014, "genre": "Sci-Fi", "rating": 8.6},
    {"title": "The Dark Knight", "year": 2008, "genre": "Action", "rating": 9.0},
    {"title": "Inception", "year": 2010, "genre": "Sci-Fi", "rating": 8.8},
    {"title": "Jaws", "year": 1975, "genre": "Thriller", "rating": 8.0},
    {"title": "Jurassic Park", "year": 1993, "genre": "Adventure", "rating": 8.1},
    {"title": "Forrest Gump", "year": 1994, "genre": "Drama", "rating": 8.8},
    {"title": "Inside Out", "year": 2015, "genre": "Animation", "rating": 8.1},
    {"title": "Harry Potter 1", "year": 2001, "genre": "Fantasy", "rating": 7.6},
    {"title": "Lord of The Rings", "year": 2001, "genre": "Fantasy", "rating": 8.8},
    {"title": "Truman Show", "year": 1998, "genre": "Drama", "rating": 8.1},
    {"title": "Matilda", "year": 1996, "genre": "Family", "rating": 6.9},
    {"title": "Frozen", "year": 2013, "genre": "Kids", "rating": 9.0},
    {"title": "Frozen 2", "year": 2017, "genre": "Kids", "rating": 9.5},
    {"title": "Beauty and the Beast", "year": 1991, "genre": "Animation", "rating": 8.0}
]

movies_file = "movies.json"

# Only create the file with the default list if it does not exist
if not os.path.exists(movies_file):
    with open(movies_file, "w", newline="") as file:
        json.dump(movies, file, indent=4)

# Read the list of movies from the file and print them
with open(movies_file, "r") as file:
    movies_from_file = json.load(file)

for movie in movies_from_file:
   print(f"🎬 {movie['title']} ({movie['year']}) | 🎭 Genre: {movie['genre']} | ⭐ Rating: {movie['rating']}")

while True:
    action = input("What would you like to do? (🔍 search | ➕ add | 🗑️ remove | 📝 edit | 🚪 exit): ")
    if action.strip().lower() == "search":
        my_movie = input("Enter a movie name: ")
        found = False
        for movie in movies_from_file:
            if my_movie.lower() == movie['title'].lower():
                print(f"Found: 🎬 {movie['title']} ({movie['year']}) | 🎭 Genre: {movie['genre']} | ⭐ Rating: {movie['rating']}")
                found = True
                break
        if not found:
            print(f"{my_movie} is not in the list of movies.")
    elif action.strip().lower() == "add":
        title = input("Enter the movie title: ")
        # Check if movie already exists
        exists = any(title.lower() == m['title'].lower() for m in movies_from_file)
        if not exists:
            year = input("Enter the year: ")
            genre = input("Enter the genre: ")
            rating = input("Enter the rating: ")
            new_movie = {"title": title, "year": year, "genre": genre, "rating": rating}
            with open(movies_file, "a", newline="") as file:
                file.write(json.dumps(new_movie) + "\n")
            print(f"Added: {title} ({year}) | Genre: {genre} | Rating: {rating}")
        else:
            print(f"{title} is already in the list of movies.")
    elif action.strip().lower() == "remove":
        movie_to_remove = input("Enter the name of the movie to remove: ")
        found = False
        for movie in movies_from_file:
            if movie_to_remove.lower() == movie['title'].lower():
                movies_from_file.remove(movie)
                found = True
                break
        if found:
            with open(movies_file, "w", newline="") as file:
                for movie in movies_from_file:
                    file.write(json.dumps(movie) + "\n")
            print(f"{movie_to_remove} has been removed from the list.")
        else:
            print(f"{movie_to_remove} is not in the list of movies.")
    elif action.strip().lower() == "edit":
        movie_to_edit = input("What movie would you like to edit? Enter the title: ")
        found = False
        for movie in movies_from_file:
            if movie_to_edit.lower() == movie['title'].lower():
                print(f"Editing: 🎬 {movie['title']} ({movie['year']}) | 🎭 Genre: {movie['genre']} | ⭐ Rating: {movie['rating']}")
                movie['title'] = input("Enter the new movie title: ") or movie['title']
                movie['year'] = input("Enter the new year: ") or movie['year']
                movie['genre'] = input("Enter the new genre: ") or movie['genre']
                movie['rating'] = input("Enter the new rating: ") or movie['rating']
                found = True
                break
        if found:
            with open(movies_file, "w", newline="") as file:
                for movie in movies_from_file:
                    file.write(json.dumps(movie) + "\n")
            print(f"Updated: 🎬 {movie['title']} ({movie['year']}) | 🎭 Genre: {movie['genre']} | ⭐ Rating: {movie['rating']}")
        else:
            print(f"{movie_to_edit} is not in the list of movies.")
    #easter egg for surprise movie
    elif action.strip().lower() == "surprise":
        if movies_from_file:
            random_movie = random.choice(movies_from_file)
            print(f"🎁 Surprise Movie: 🎬 {random_movie['title']} ({random_movie['year']}) | 🎭 Genre: {random_movie['genre']} | ⭐ Rating: {random_movie['rating']}")
        else:
            print("No movies available for a surprise.")
    elif action.strip().lower() == "exit":
        print("Exiting the movie list. Goodbye!")
        break





# Read the updated list of movies from the file and print them
updated_movies = []
with open(movies_file, "r", newline="") as file:
    for line in file:
        updated_movies.append(json.loads(line))

for movie in updated_movies:
    print(f"Updated movie list!: 🎬 {movie['title']} ({movie['year']}) | 🎭 Genre: {movie['genre']} | ⭐ Rating: {movie['rating']}")

