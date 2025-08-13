import os
import json
import profile as sys_profile
import random
import mongo


current_user = None
current_role = None

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "pizza"

# Default movie list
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


# Default user list
default_users = [
    {"username": ADMIN_USERNAME, "password": ADMIN_PASSWORD, "role": "admin", "favorites": []},
    {"username": "Ash", "password": "Ash", "role": "user", "favorites": []},
]

movies_file = "movies.json"
favorites_file = "favorites.json"

def register():
    username = input("Enter new username: ").strip()
    password = input("Enter new password: ").strip()
    role = input("Enter role (user/admin): ").strip().lower()
    if role == "admin":
        print("🚫 Admin role cannot be assigned.")
        login()

    if role not in ["user", "admin"]:
        print("❌ Invalid role. Defaulting to 'user'.")
        role = "user"

    mongo.add_user(username, password, role)


def login():
    global current_user, current_role

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    user_data = mongo.get_user(username)
    if not user_data:
        print("❌ No such user.")
        if input("would you like to register? (y/n): ").strip().lower() == "y":
            register()
        return False

    if not (user_data["password"], password):
        print("❌ Incorrect password.")
        return False

    current_user = username
    current_role = user_data["role"]
    print(f"👤 Logged in as {current_user} ({current_role})")
    return True


def add_profile(username, password="password", role="user"):
    existing = mongo.get_profiles(username)
    if existing:
        print(f"👤 Profile for '{username}' already exists.")
    else:
        profile = {
            "name": username,
            "favorites": [],
            "password": password,
            "role": role if role in ["user", "admin"] else "user"
        }
        mongo.add_profile(profile)
        print("✅ Profile created successfully!")


def list_profiles():
    print("Get All user profiles:")
    profiles = mongo.get_all_profiles()
    for p in profiles:
        print(f"- {p['name']}")


def switch_user():
    global current_user, current_role
    print("🔁 Switching user...")
    login()


def load_movies():
    """Load movies from the JSON file."""
    mongo.load_movies_from_file(movies_file)

# ✅ Game Mode (Extras)
def game_mode():
    print("🎮 Welcome to the 🎲 Movie Games and Extras section!\n")
    score = 0

    while True:
        print("Choose an activity:")
        choice = input("🎉 Fun Facts / ❓ Movie Quiz / 🎯 Guess the Movie / 🏁 Score / 🔙 Back: ").strip().lower()

        if choice == "fun facts":
            facts = [
                "🎥 The first movie ever made was in 1888!",
                "🎬 The longest film ever made is over 85 hours long 😲",
                "🍿 Popcorn was banned in movie theaters in the 1920s!",
                "👀 Pixar’s ‘Up’ has only 1,138 spoken words in the first 45 minutes!",
                "🎞️ The most expensive movie ever made is *Pirates of the Caribbean: On Stranger Tides* ($379M)",
                "🎭 The Oscar statuette’s official name is the 'Academy Award of Merit'.",
                "🎤 The first movie with sound was 'The Jazz Singer' in 1927.",
                "🦖 The T-Rex roar in Jurassic Park was a mix of dog, penguin, tiger, alligator, and elephant sounds!",
                "🎬 Alfred Hitchcock never won an Oscar for Best Director.",
                "🎥 The first feature-length animated film was 'Snow White and the Seven Dwarfs' (1937)."
            ]
            print("🎉 Fun Fact: " + random.choice(facts) + "\n")

        elif choice == "movie quiz":
            questions = [
                {"question": "Which movie features the quote: 'I'll be back'?",
                 "options": ["A) The Terminator", "B) Star Wars", "C) Titanic", "D) The Matrix"], "answer": "a"},
                {"question": "What movie has the famous line: 'Why so serious?'",
                 "options": ["A) Joker", "B) The Dark Knight", "C) Deadpool", "D) Batman Begins"], "answer": "b"},
                {"question": "Which Pixar movie is set in the mind of a young girl?",
                 "options": ["A) Soul", "B) Coco", "C) Inside Out", "D) Turning Red"], "answer": "c"},
                {"question": "In which film do blue aliens live on the planet Pandora?",
                 "options": ["A) Avatar", "B) Star Trek", "C) Dune", "D) Interstellar"], "answer": "a"},
                {"question": "Which musical features the song 'Let It Go'?",
                 "options": ["A) Moana", "B) Tangled", "C) Frozen", "D) Encanto"], "answer": "c"},
                {"question": "Which movie brought dinosaurs back to life on an island?",
                 "options": ["A) Jurassic World", "B) Jurassic Park", "C) The Lost World", "D) King Kong"], "answer": "b"},
                {"question": "Which movie is about entering people’s dreams?",
                 "options": ["A) Inception", "B) Shutter Island", "C) The Matrix", "D) Interstellar"], "answer": "a"},
                {"question": "What Marvel movie features the villain Thanos?",
                 "options": ["A) Avengers: Endgame", "B) Iron Man", "C) Thor", "D) Black Widow"], "answer": "a"}
            ]
            q = random.choice(questions)
            print("\n❓ " + q["question"])
            for opt in q["options"]:
                print(opt)
            ans = input("Your answer (A/B/C/D): ").strip().lower()
            if ans == q["answer"]:
                print("✅ Correct! 🎉")
                score += 1
            else:
                print(f"❌ Nope! The correct answer was {q['answer'].upper()})")
            print()

        elif choice == "guess the movie":
            emoji_game = [
                {"emoji": "🧑🕶️💊🚫🖥️", "answer": "The Matrix"},
                {"emoji": "🧊❄️👭👑", "answer": "Frozen"},
                {"emoji": "🐟🔍🌊", "answer": "Finding Nemo"},
                {"emoji": "🧙‍♂️💍🔥", "answer": "Lord of the Rings"},
                {"emoji": "🦖🌴💥", "answer": "Jurassic Park"},
                {"emoji": "🧸🚀🌌", "answer": "Toy Story"},
                {"emoji": "🦁👑🌅", "answer": "The Lion King"},
                {"emoji": "🚢❄️💔🎻", "answer": "Titanic"},
                {"emoji": "🧙‍♂️⚡🏰🦉", "answer": "Harry Potter"}
            ]
            round = random.choice(emoji_game)
            print(f"\n🎯 Guess the Movie from these emojis:\n{round['emoji']}")
            guess = input("Your guess: ").strip().lower()
            correct = round["answer"].lower().replace(" ", "")
            user_guess = guess.replace(" ", "")
            if user_guess == correct:
                print("👏 Correct! You're a movie emoji master! 🏆\n")
                score += 1
            else:
                hint = input("😅 Not quite. Want a hint? (y/n): ").strip().lower()
                if hint == "y":
                    print(f"📍 Hint: It starts with: {round['answer'][0]} and has {len(round['answer'])} letters.")
                    guess2 = input("Try again: ").strip().lower().replace(" ", "")
                    if guess2 == correct:
                        print("✅ Nice! Got it on the second try! 🎉\n")
                        score += 1
                    else:
                        print(f"❌ Nope! The correct answer was '{round['answer']}'\n")
                else:
                    print(f"❌ The correct answer was: '{round['answer']}'\n")

        elif choice == "score":
            print(f"🏆 Your current score is: {score} points! Keep it up! 🎉\n")
        
        elif choice == "back":
            print("🔙 Returning to main menu...\n")
            break
       
        else:
            print("❗ Invalid choice. Please try again.\n")

# ✅ Browse Mode
def browse_mode():
    movies = mongo.get_movies()

    if not movies:
        print("❗ No movies found. Please add some first!")
        return

    favorites = []
    if os.path.exists(favorites_file):
        with open(favorites_file, "r") as f:
            favorites.extend(json.load(f()))
    while True:
        choice = input("\n🔍 Would you like to (search 🔎), (list 📂), (favorites ❤️), or (back 🔙)? ").strip().lower()
#keep surprise hidden :3
        if choice == "search":
            my_movie = input("🎬 Enter a movie name: ")
            found = False
            for movie in movies:
                if my_movie.lower() == movie['title'].lower():
                    print(f"✅ Found: 🎥 {movie['title']} ({movie['year']}) | 🎭 {movie['genre']} | ⭐ {movie['rating']}")
                    found = True
                    break
            if not found:
                print(f"❌ Movie '{my_movie}' not found 😢.")

            if found:
                # Ask if user wants to add to favorites
                fav_choice = input("❤️ Add this movie to favorites? (yes/no): ").strip().lower()
                if fav_choice == 'yes':
                        if movie['title'] not in [m['title'] for m in favorites]:
                            favorites.append(movie)
                            mongo.update_profile(current_user, {"favorites": favorites})
                            print(f"✅ Added '{movie['title']}' to your favorites!")
                        else:
                            print("⚠️ Already in favorites.")

                else:
                    favorite_movie = next(m for m in movies if m['title'].lower() == my_movie.lower())
                    favorites.append(favorite_movie)
                    with open(favorites_file, "a") as f:
                        f.write(json.dumps(favorite_movie) + "\n")
                    print(f"✅ Added '{favorite_movie['title']}' to favorites!")

        elif choice == "list":
            method = input("📊 list by (genre 🎭 / rating ⭐ / year 📅): ").strip().lower()


            if method == "genre":
                print("\n📂 Listing by Genre:")
                genre_dict = {}
                for movie in movies:
                    genre = movie['genre']
                    genre_dict.setdefault(genre, []).append(movie)
                for genre in sorted(genre_dict.keys()):
                    print(f"\n🎭 {genre.upper()}")
                    for m in genre_dict[genre]:
                        print(f"🎬 {m['title']} ({m['year']}) | ⭐ {m['rating']}")

            elif method == "rating":
                print("\n📈 Listing by Rating (Highest to Lowest):")
                sorted_movies = sorted(movies, key=lambda m: m['rating'], reverse=True)
                for movie in sorted_movies:
                    print(f"🎬 {movie['title']} ({movie['year']}) | 🎭 {movie['genre']} | ⭐ {movie['rating']}")

            elif method == "year":
                print("\n📅 Listing by Year (Latest to Oldest):")
                sorted_movies = sorted(movies, key=lambda m: m['year'], reverse=True)
                for movie in sorted_movies:
                    print(f"🎬 {movie['title']} ({movie['year']}) | 🎭 {movie['genre']} | ⭐ {movie['rating']}")

            else:
                print("❌ Invalid listing method. Please choose genre, rating, or year.")

        elif choice == "favorites":
            if favorites:
                print("\n❤️ Your Favorite Movies:")
                for fav in favorites:
                    print(f"🎬 {fav['title']} ({fav['year']}) | 🎭 {fav['genre']} | ⭐ {fav['rating']}")

            profile = mongo.get_profiles(current_user)
            if profile:
                print(profile) # assuming usernames are unique
                favorites = profile.get("favorites", [])

            if favorites:
                print("\n❤️ Your Favorite Movies:")
                for fav in favorites:
                    print(f"🎬 {fav['title']} ({fav['year']}) | 🎭 {fav['genre']} | ⭐ {fav['rating']}")
            else:
                print("❌ You have no favorites yet.")
       
       #keep surprise hidden :3
        elif choice == "surprise":
            if movies:
                movie = random.choice(movies)
                print(f"🎁 Surprise Pick! 🎬 {movie['title']} ({movie['year']}) | 🎭 {movie['genre']} | ⭐ {movie['rating']}")
            else:
                print("📭 No movies available.")

        elif choice == "back":
            print("🔙 Returning to main menu...\n")
            break

        else:
            print("❗ Invalid choice. Try again!")    

# ✅ Action Mode
def action_mode():
    movies = mongo.get_movies()
    print("⚙️ Admin controls activated!")

    while True:
        action = input("\n🎬 What would you like to do? ➕ add | 🗑️ remove | 📝 edit | 🔙 back: ").strip().lower()

        if action == "add":
            title = input("🎞️ Movie title: ")
            if any(title.lower() == m['title'].lower() for m in movies):
                print("⚠️ Movie already exists!")
                continue
            year = int(input("📅 Year: "))
            genre = input("🎭 Genre: ")
            rating = float(input("⭐ Rating (1–10): "))
            new_movie = {"title": title, "year": year, "genre": genre, "rating": rating}
            movies.append(new_movie)
            mongo.save_movies(movies)
            print("✅ Movie added successfully! 🍿")

        elif action == "remove":
            title = input("🗑️ Movie to remove: ")
            found = False
            for movie in movies:
                if movie['title'].lower() == title.lower():
                    movies.remove(movie)
                    found = True
                    break
            if found:
                mongo.save_movies(movies)
                print("🗑️ Movie removed.")
            else:
                print("❌ Movie not found.")

        elif action == "edit":
            title = input("📝 Movie to edit: ")
            for movie in movies:
                if movie['title'].lower() == title.lower():
                    print(f"✏️ Editing: 🎬 {movie['title']} ({movie['year']})")
                    movie['title'] = input("New title (or press Enter to keep): ") or movie['title']
                    movie['year'] = int(input("New year (or Enter to keep): ") or movie['year'])
                    movie['genre'] = input("New genre (or Enter to keep): ") or movie['genre']
                    movie['rating'] = float(input("New rating (or Enter to keep): ") or movie['rating'])
                    mongo.save_movies(movies)
                    print("✅ Movie updated!")
                    break
            else:
                print("❌ Movie not found.")

        elif action == "back":
            print("🔙 Returning to main menu...\n")
            break
        
        else:
            print("❓ Invalid option. Try again!")

def profiles_mode():
    while True:
        print("\n👤 Admin Profile Management:")
        action = input("Choose an action ➕ add | ❌ delete | ✏️ edit | 📄 view | 🔙 back: ").strip().lower()

        if action == "view":
            profiles = mongo.get_all_profiles()
            if not profiles:
                print("📭 No profiles found.")
            else:
                print("\n📄 All User Profiles:")
                for profile in profiles:
                    print(f"- {profile['name']}")

        elif action == "add":
            username = input("Enter a new username: ").strip()
            if mongo.get_profiles(username):
                print("⚠️ Username already exists.")
            else:
                password = input("Enter password: ").strip()
                role = input("Enter role (user/admin): ").strip().lower()
                add_profile(username, password, role)

        elif action == "delete":
            username = input("Enter username to delete: ").strip()
            profile = mongo.get_profiles(username)
            if profile:
                confirm = input(f"❗ Are you sure you want to delete '{username}'? (yes/no): ").strip().lower()
                if confirm == "yes":
                    mongo.delete_profile(username)
                    print(f"🗑️ Profile '{username}' deleted.")
            else:
                print("❌ Profile not found.")

        elif action == "edit":
            edit_field = input("Edit username or password? (username/password): ").strip().lower()
            if edit_field not in ["username", "password"]:
                print("❗ Invalid option. Please choose 'username' or 'password'.")
                continue
            if edit_field == "username":
                old_username = input("Enter current username: ").strip()
                profile = mongo.get_profiles(old_username)
                if not profile:
                    print("❌ Profile not found.")
                    continue

                new_username = input("Enter new username: ").strip()
                if mongo.get_profiles(new_username):
                    print("⚠️ A profile with that new username already exists.")
                    continue

                mongo.rename_profile(old_username, new_username)
                print(f"✏️ Renamed '{old_username}' → '{new_username}'.")
            
            if edit_field == "password":
                username = input("Enter username to edit password: ").strip()
                profile = mongo.get_profiles(username)
            
                if not profile:
                    print("❌ Profile not found.")
                    continue
                current_password = input("Enter current password: ").strip()
                if current_password != profile["password"]:
                    print("❌ Incorrect password.")
                    continue
                print(f"Editing password for: {username}")
                if profile["role"] == "admin":
                    print("🚫 Admin password cannot be changed.")
                    continue
                if profile["role"] == "user":
                    print("✏️ Editing user password.")
                else:
                    print("⚠️ Unknown role. Cannot edit password.")
                    continue
                
                # Prompt for new password
                new_password = input("Enter new password: ").strip()
                mongo.edit_password(username, new_password)
                print(f"✏️ Password for '{username}' updated.")

        elif action == "back":
            print("🔙 Returning to main menu...\n")
            break

        else:
            print("❗ Invalid option. Try again.")


# Main pipeline function to start the configurations
if __name__ == "__main__":

    while True:
        logged_in = login()
        if logged_in:

            load_movies()
            print(f"🎥 Welcome to the Movie Manager, {current_user}! 🍿")

            while True:
                print("Choose a mode: (extras 🎮 | browse 🔍 | action 🎬 | profiles 👥 | switch 🔁 | quit 🚪 )")
                menu = input("\n🍿 What would you like to do? ").strip().lower()

                if menu == "extras":
                    game_mode()
                elif menu == "browse":
                    browse_mode()
                elif menu == "action":
                    if current_role == "admin":
                        action_mode()
                    else:
                        print("🚫 Only admins can access Action Mode!")
                elif menu == "profiles":
                    if current_role == "admin":
                        profiles_mode()
                    else:
                        print("🚫 Only admins can access Profile Management Mode!")
                        register()
                elif menu == "switch":
                    switch_user()
                    break
                elif menu == "quit":
                    print("🎥 Thanks for visiting the Movie Manager! 🎬 Bye-bye! 👋")
                    exit()
                else:
                    print("❗ Invalid command. Please try again.")