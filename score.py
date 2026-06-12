import sqlite3
from textblob import TextBlob

conn = sqlite3.connect("omdb_movies.db")
movies = conn.execute("SELECT title, plot FROM movies").fetchall()
for title, plot in movies:
    score = TextBlob(plot or "").sentiment.polarity
    print(f"{title}: {round(score, 2)}")
conn.close()