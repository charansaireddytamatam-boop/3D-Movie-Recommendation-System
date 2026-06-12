import sqlite3
import requests
import time

# --- CONFIGURATION ---
API_KEY = "b20f9215"
DB_NAME = "omdb_movies.db"
SEARCH_KEYWORDS = [
    "Sarrainodu", "Pushpa: The Rise", "Pushpa: The Rule - Part 2",
    "Baahubali: The Beginning", "Baahubali 2: The Conclusion", "RRR",
    "K.G.F: Chapter 1", "K.G.F: Chapter 2", "Vikram", "Kaithi",
    "Jailer", "Master", "Hit", "HIT: The 2nd Case", "HIT: The 3rd Case",
    "Salaar", "Saaho", "Pathaan", "Committee Kurrollu",
    "Rangasthalam", "Jai Lava Kusa", "Ala Vaikunthapurramuloo",
    "Aravindha Sametha", "Sarileru Neekevvaru",
    "Waltair Veerayya", "Srimanthudu", "Maharshi",
    "Happy Days", "3 Idiots", "Like Stars on Earth", "Dangal", 
    "Kesari", "Bajrangi Bhaijaan", "Dhurandhar", "Dhurandhar: The Revenge",
    "M.S. Dhoni: The Untold Story", "Chhichhore", "Stree", "Sachin: A Billion Dreams",
    "83", "Brahmastra: Part One – Shiva", "Bang Bang", "War", "Tiger Zinda Hai",     
    "Dhoom 3", "Dhoom 2", "Dhoom", "Happy New Year", "Yeh Jawaani Hai Deewani",
    "Ae Dil Hai Mushkil", "Uri: The Surgical Strike", "Shershaah",
    "Gangotri", "Anand", "Geethanjali", "Nuvvostanante Nenoddantana", "Manmadhudu",
    "Manmadhudu 2", "Nuvvostanante Nenoddantana", "Race Gurram", "Naa Peru Surya, Naa Illu India", 
    "Duvvada Jagannadham", "Arya", "Arya 2", "S/O Satyamurthy", "Desamuduru", "Iddarammayilatho",
    "Goodachari", "Kshanam", "Evaru", "Ee Nagaraniki Emaindi", "Little Hearts", "V", "Mahanati",
    "Mayabazar", "Housefull", "Housefull 2", "Housefull 3", "Housefull 4", "Housefull 5",
    "Sholay", "War", "War 2", "Manjummel Boys", "Tik Tik Tik", "Antariksham 9000 KMPH",
    "Mission Mangal", "Rocketry: The Nambi Effect", "Dil Bechara", "Kedarnath", "PK", "Badrinath",
    "Brindavanam", "Karthikeya 2", "Karthikeya", "Arjun Suravaram", "Kirrak Party", "Ekkadiki Pothavu Chinnavada (ఎక్కడికి పోతావు చిన్నవాడా)",
    "Swamy Ra Ra", "Hi Nanna", "Pelli Choopulu", "Dasara", "Saripodhaa Sanivaaram", "Shyam Singha Roy",
    "Jersey", "Eega", "Ante Sundharaniki", "Gang Leader", "Ninnu Kori", "Bhale Bhale Magadivoy",
    "Court - State Vs. A Nobody", "Gentleman", "Yevade Subramanyam", "Krishna Gaadi Veera Prema Gaadha",
    "Bheemli Kabadi Jattu", "Kalki 2898 AD", "Mirchi", "Radhe Shyam", "Billa", "Darling", "Chatrapathi",
    "Rebel", "Varsham", "Pournami", "Dhruva", "Magadheera", "Orange", "Bruce Lee: The Fighter", "Rachcha"
]

PLACEHOLDER_POSTER = "https://images.unsplash.com/photo-1485846234645-a62644f84728?q=80&w=2059&auto=format&fit=crop"

def setup_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Movies table — with poster column included
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            imdb_id TEXT PRIMARY KEY,
            title TEXT,
            year TEXT,
            genre TEXT,
            director TEXT,
            plot TEXT,
            imdb_rating TEXT,
            poster TEXT
        )
    ''')

    # Users table (needed by app.py for login/register)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')

    conn.commit()
    print("Database ready.")
    return conn

def search_and_save(conn):
    cursor = conn.cursor()
    print(f"\nFetching {len(SEARCH_KEYWORDS)} movies...\n")

    saved = 0
    skipped = 0
    failed = 0

    for keyword in SEARCH_KEYWORDS:
        url = f"http://www.omdbapi.com/?apikey={API_KEY}&t={keyword}&type=movie&plot=full"

        try:
            response = requests.get(url)
        except Exception as e:
            print(f"  [ERROR] Connection failed for '{keyword}': {e}")
            failed += 1
            continue

        if response.status_code != 200:
            print(f"  [ERROR] HTTP {response.status_code} for '{keyword}'")
            failed += 1
            continue

        details = response.json()

        if details.get('Response') != 'True':
            print(f"  [NOT FOUND] '{keyword}' — {details.get('Error', 'Unknown error')}")
            failed += 1
            continue

        imdb_id = details.get('imdbID')

        # Check if already in DB
        cursor.execute("SELECT 1 FROM movies WHERE imdb_id = ?", (imdb_id,))
        if cursor.fetchone():
            print(f"  [SKIP] {details['Title']} (already exists)")
            skipped += 1
            continue

        # Use placeholder if poster is missing or N/A
        poster = details.get('Poster')
        if not poster or poster == 'N/A':
            poster = PLACEHOLDER_POSTER

        cursor.execute('''
            INSERT OR IGNORE INTO movies
            (imdb_id, title, year, genre, director, plot, imdb_rating, poster)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            imdb_id,
            details.get('Title'),
            details.get('Year'),
            details.get('Genre'),
            details.get('Director'),
            details.get('Plot'),
            details.get('imdbRating'),
            poster
        ))
        conn.commit()
        print(f"  [SAVED] {details['Title']} ({details.get('Year')}) — IMDb: {details.get('imdbRating')}")
        saved += 1

        time.sleep(0.5)

    print(f"\n--- Done ---")
    print(f"  Saved:   {saved}")
    print(f"  Skipped: {skipped}")
    print(f"  Failed:  {failed}")

def show_all_movies(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT title, year, imdb_rating FROM movies ORDER BY imdb_rating DESC")
    rows = cursor.fetchall()
    print(f"\n--- Movies in Database ({len(rows)} total) ---")
    for row in rows:
        print(f"  {row[0]} ({row[1]}) — IMDb: {row[2]}")

if __name__ == "__main__":
    connection = setup_database()
    search_and_save(connection)
    show_all_movies(connection)
    connection.close()
    print("\nDatabase update complete. Check 'omdb_movies.db'")