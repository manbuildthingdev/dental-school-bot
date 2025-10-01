import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "db", "resources.db")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        keyword TEXT NOT NULL,
        answer TEXT NOT NULL,
        url TEXT NOT NULL,
        source TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

def get_resources():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT keyword, answer, url, source FROM resources")
    rows = cursor.fetchall()
    conn.close()
    return [{"keyword": r[0], "answer": r[1], "url": r[2], "source": r[3]} for r in rows]

def add_resource(keyword, answer, url, source):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO resources (keyword, answer, url, source) VALUES (?, ?, ?, ?)",
        (keyword.lower(), answer, url, source),
    )
    conn.commit()
    conn.close()

# ---- New count functions ----
def count_files():
    # Example: later tie to file storage; for now return 0
    return 0

def count_urls():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM resources")
    (count,) = cursor.fetchone()
    conn.close()
    return count

def count_users():
    # Example: tie to auth DB; for now return 1 admin
    return 1
