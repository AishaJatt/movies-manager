# 🎬 Movie Manager Application

A comprehensive movie management system with user authentication, favorites tracking, and interactive games built in Python with MongoDB integration.

## 📋 Table of Contents
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [File Structure](#file-structure)
- [User Roles](#user-roles)
- [Modes & Features](#modes--features)
- [MongoDB Integration](#mongodb-integration)
- [Contributing](#contributing)

## ✨ Features

### 🎮 Entertainment Modes
- **Fun Facts**: Discover interesting movie trivia
- **Movie Quiz**: Test your movie knowledge with multiple choice questions
- **Emoji Movie Game**: Guess movies from emoji clues
- **Score Tracking**: Keep track of your quiz performance

### 🔍 Movie Browsing
- **Search**: Find specific movies by title
- **Browse**: Filter movies by genre, rating, or year
- **Favorites**: Save and manage your favorite movies
- **Surprise Pick**: Get random movie recommendations

### ⚙️ Admin Controls
- **Movie Management**: Add, edit, and remove movies
- **User Management**: Create, edit, and delete user profiles
- **Role Management**: Assign user or admin roles

### 👤 User System
- **Authentication**: Secure login/registration system
- **User Profiles**: Personal favorites and settings
- **Role-based Access**: Different permissions for users and admins

## 🛠️ Prerequisites

- Python 3.7+
- MongoDB (local or cloud instance)
- Required Python packages:
  - `pymongo` (for MongoDB integration)
  - `json` (built-in)
  - `os` (built-in)
  - `random` (built-in)

## 📦 Installation

1. **Clone or download** the project files
2. **Install MongoDB** and ensure it's running
3. **Install required packages**:
   ```bash
   pip install pymongo
   ```
4. **Set up the project structure**:
   ```
   app/
   ├── main.py
   ├── mongo.py
   ├── movies.json
   └── README.md
   ```

## 🚀 Usage

### Starting the Application
```bash
python main.py
```

### First Time Setup
1. The application will prompt you to log in
2. Use the default admin credentials:
   - **Username**: `admin`
   - **Password**: `pizza`
3. Or register a new user account

### Default Users
- **Admin**: username: `admin`, password: `pizza`
- **Regular User**: username: `Ash`, password: `Ash`

## 📁 File Structure

```
app/
├── main.py           # Main application file
├── mongo.py          # MongoDB integration module
├── movies.json       # Movie database (JSON format)
├── favorites.json    # User favorites storage
└── README.md         # This documentation
```

## 👥 User Roles

### 🔧 Admin Users
- Full access to all features
- Can manage movies (add, edit, delete)
- Can manage user profiles
- Can assign roles to other users
- Access to admin-only modes

### 👤 Regular Users
- Can browse and search movies
- Can add movies to favorites
- Can play games and view fun facts
- Can register new accounts
- Limited to user-level permissions

## 🎯 Modes & Features

### 🎮 Extras Mode
Interactive entertainment features:

#### 🎉 Fun Facts
- Discover fascinating movie trivia
- Random facts about cinema history
- Educational and entertaining content

#### ❓ Movie Quiz
- Multiple choice questions about movies
- Score tracking system
- Questions covering various movie genres and eras

#### 🎯 Guess the Movie
- Emoji-based movie guessing game
- Hints available for difficult puzzles
- Score points for correct guesses

### 🔍 Browse Mode

#### 🔎 Search
- Find movies by exact title match
- Add found movies to favorites
- Case-insensitive search

#### 📂 List Movies
- **By Genre**: Movies grouped by genre
- **By Rating**: Sorted from highest to lowest
- **By Year**: Sorted from newest to oldest

#### ❤️ Favorites
- View your personal favorite movies
- Managed through user profiles
- Persistent across sessions

### 🎬 Action Mode (Admin Only)
Movie database management:

#### ➕ Add Movies
- Add new movies with title, year, genre, and rating
- Duplicate prevention
- Input validation

#### 🗑️ Remove Movies
- Delete movies from the database
- Confirmation prompts
- Case-insensitive movie search

#### 📝 Edit Movies
- Modify existing movie information
- Update title, year, genre, or rating
- Preserve existing data option

### 👥 Profiles Mode (Admin Only)
User management system:

#### 📄 View Profiles
- List all registered users
- Display usernames and basic info

#### ➕ Add Users
- Create new user accounts
- Set passwords and roles
- Username uniqueness validation

#### ❌ Delete Users
- Remove user accounts
- Confirmation prompts for safety

#### ✏️ Edit Users
- **Username Changes**: Rename user accounts
- **Password Updates**: Change user passwords
- **Role Management**: Assign admin/user roles

## 🗄️ MongoDB Integration

The application uses MongoDB for data persistence through the `mongo.py` module:

### Collections
- **Users**: User authentication and profile data
- **Movies**: Movie database with metadata
- **Profiles**: User preferences and favorites

### Key Functions
- `add_user()`: Create new user accounts
- `get_user()`: Retrieve user data
- `get_movies()`: Fetch movie database
- `save_movies()`: Update movie database
- `update_profile()`: Modify user profiles

## 🎨 User Interface

The application features an emoji-rich command-line interface:
- 🎬 Movie-themed emojis throughout
- Clear menu navigation
- Color-coded status messages
- Intuitive command shortcuts

## 🔐 Security Features

- Password-protected user accounts
- Role-based access control
- Admin privilege restrictions
- Secure user registration process

## 🐛 Error Handling

- Input validation for all user inputs
- Graceful handling of missing data
- Clear error messages with emoji indicators
- Fallback options for failed operations

## 🚧 Future Enhancements

Potential features for future versions:
- Movie ratings and reviews
- Advanced search filters
- Movie recommendations algorithm
- Export/import functionality
- Web interface
- Movie poster integration
- Social features (sharing favorites)

## 📝 Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under standard terms.

## 🎭 Movie Data

The application comes with a curated list of popular movies across various genres:
- Sci-Fi classics (The Matrix, Interstellar, Inception)
- Action blockbusters (The Dark Knight, Avengers)
- Animated favorites (Frozen, Inside Out, Toy Story)
- Drama masterpieces (The Shawshank Redemption, Forrest Gump)
- And many more!

## 🤝 Support

For issues, questions, or suggestions:
- Check the code comments for detailed explanations
- Review the error messages for troubleshooting hints
- Ensure MongoDB is properly configured and running

---

**Enjoy exploring the world of movies! 🍿**
