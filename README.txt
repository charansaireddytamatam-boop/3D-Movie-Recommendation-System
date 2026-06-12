# 🎬 CineScope 3D — Movie Database & Sentiment Explorer

A Flask-based movie browsing web app powered by the OMDb API, featuring a futuristic 3D-themed UI, user authentication, AI-driven plot sentiment analysis, and genre-based recommendations.

## Features

- **User Authentication** — Secure registration and login with hashed passwords (Flask-Login + Werkzeug)
- **Movie Database** — SQLite database populated from the OMDb API with title, year, genre, director, plot, IMDb rating, and poster
- **Search** — Search movies by title from the browse page
- **AI Sentiment Analysis** — Each movie's plot is analyzed with TextBlob to classify it as Positive, Negative/Dark, or Neutral
- **Verdict Scoring** — Movies are tagged "Excellent" or "Bad" based on IMDb rating threshold
- **Smart Recommendations** — Genre-based "you might also like" suggestions on each movie's detail page
- **Immersive UI** — 3D animated starfield, neon/cyberpunk styling, and parallax effects on login/register/browse pages

## Tech Stack

- **Backend**: Python, Flask, Flask-Login
- **Database**: SQLite
- **NLP**: TextBlob (sentiment analysis)
- **External API**: [OMDb API](https://www.omdbapi.com/)
- **Frontend**: HTML5, CSS3 (custom animations), vanilla JavaScript (Canvas starfield)
- **Fonts**: Orbitron, Rajdhani, Playfair Display, Lato (Google Fonts)

## Project Structure

```
.
├── app.py                  # Main Flask application
├── fetch_omdb.py            # Populates database with movies from OMDb API
├── refresh_data.py          # Rebuilds database from scratch with fresh OMDb data
├── add_poster_column.py     # Migration: adds 'poster' column to movies table
├── fix_posters.py            # Fixes missing/N-A posters with placeholder image
├── setup_users.py           # Creates the users table
├── score.py                  # Standalone sentiment score checker
├── omdb_movies.db            # SQLite database
├── templates/
│   ├── index.html           # Browse/search page
│   ├── movie_details.html   # Movie detail + recommendations page
│   ├── login.html           # Login page
│   └── register.html        # Registration page
└── README.md
```

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/cinescope-3d.git
   cd cinescope-3d
   ```

2. **Install dependencies**
   ```bash
   pip install flask flask-login werkzeug requests textblob
   python -m textblob.download_corpora
   ```

3. **Get an OMDb API key**
   - Sign up at [omdbapi.com](https://www.omdbapi.com/apikey.aspx) for a free API key
   - Replace `API_KEY` in `fetch_omdb.py` / `refresh_data.py` with your key

4. **Set up the database**
   ```bash
   python fetch_omdb.py        # Creates DB and fetches movie data
   python setup_users.py       # Ensures users table exists
   python add_poster_column.py # Adds poster column if missing
   python fix_posters.py       # Fixes any broken poster URLs
   ```

5. **Run the app**
   ```bash
   python app.py
   ```
   The app runs on `http://127.0.0.1:5001`

6. **Register an account** and log in to start browsing movies.

## Notes

- Move all `.html` files into a `templates/` folder for Flask to render them correctly.
- `app.secret_key` should be changed and stored securely (e.g., environment variable) before any production use.

## License

This project is open source and available under the [MIT License](LICENSE).