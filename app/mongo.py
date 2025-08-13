import json
from pymongo import MongoClient, errors
from collections.abc import MutableMapping



def load_movies_from_file(file_path):
# Connect to MongoDB running in Docker
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    collection = db['movies']
    collection.create_index("title", unique=True)
    # Load JSON file
    with open('movies.json') as file:
        data = json.load(file)

    # Insert into MongoDB (handle list or single record)
    if isinstance(data, list):
        try:
            collection.insert_many(data, ordered=False)
        except errors.BulkWriteError as e:
            for error in e.details['writeErrors']:
                #   print("Skipped duplicate:", error['op'].get('title', 'Unknown'))
                pass
    else:
        collection.insert_one(data)

def get_movies():
    """Retrieve all movies from MongoDB."""
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    collection = db['movies']
    return list(collection.find({}, {'_id': 0}))  # Exclude MongoDB's _id field

def save_movies(movies):
    """Save movies to MongoDB."""
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    collection = db['movies']
    collection.delete_many({})  # Clear existing movies
    if movies:
        try:
            collection.insert_many(movies, ordered=False)
        except errors.BulkWriteError as e:
            for error in e.details['writeErrors']:
                print("Skipped duplicate:", error['op'].get('title', 'Unknown'))

def add_profile(profile: dict):
    """Add a new profile to MongoDB."""
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    collection = db['profiles']

    # Validate the profile structure
    if not isinstance(profile, MutableMapping):
        print("❌ Invalid profile: must be a dictionary.")
        return

    if "name" not in profile:
        print("❌ Missing required fields: 'name' is required.")
        return

    try:
        collection.insert_one(profile)
        print("✅ Profile added successfully!")
    except errors.DuplicateKeyError:
        print("❌ Profile already exists.")
    except Exception as e:
        print(f"❌ Insert failed: {e}")


def get_db():
    """Get the MongoDB database instance."""
    client = MongoClient('localhost', 27017)
    return client["admin_db"]

# Create a new account
def add_user(username, password, role="user"):
    db = get_db()
    profiles = db["profiles"]

    if profiles.find_one({"username": username}):
        print("⚠️ User already exists.")
        return False

    profile = {
        "name": username,
        "password": password,
        "role": role,
        "favorites": []
    }

    profiles.insert_one(profile)
    print(f"✅ {role.capitalize()} '{username}' created successfully.")
    return True


def update_profile(username, updates):
    """Update a profile by username in MongoDB."""
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    profiles_collection = db['profiles']
    profiles_collection.update_one({"name": username}, {"$set": updates})


def get_profiles(username):
    """Retrieve a profile by username from MongoDB."""
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    profiles_collection = db['profiles']
    print(profiles_collection)
    result = profiles_collection.find_one({"name": username}, {"_id": 0})
    return result

def get_all_profiles():
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    profiles_collection = db['profiles']
    print(profiles_collection)
    return list(profiles_collection.find({}, {"_id": 0}))


def delete_profile(username):
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    profiles_collection = db['profiles']
    profiles_collection.delete_one({"name": username})

def rename_profile(old_username, new_username):
    client = MongoClient('localhost', 27017)
    db = client['admin_db']
    profiles_collection = db['profiles']
    profile = profiles_collection.find_one({"name": old_username})
    if profile:
        profile["name"] = new_username
        profiles_collection.delete_one({"name": old_username})
        profiles_collection.insert_one(profile)

def get_user(username):
    db = get_db()
    print(f"Retrieving profile for {username}...")
    return db["profiles"].find_one({"name": username})

def add_favorite(username, movie_title):
    db = get_db()
    db["profiles"].update_one(
        {"name": username},
        {"$addToSet": {"favorites": movie_title}}
    )

def get_favorites(username):
    db = get_db()
    profile = db["profiles"].find_one({"name": username})
    return profile.get("favorites", []) if profile else []

def edit_password(username, new_password):
    db = get_db()
    db["profiles"].update_one(
        {"name": username},
        {"$set": {"password": new_password}}
    )