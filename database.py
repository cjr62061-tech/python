# STATEMENT: Database - SQLite use kar raha hu, simple aur tez
import sqlite3

def init_db():
    conn = sqlite3.connect("world.db")
    c = conn.cursor()
    # STATEMENT: Chat wali table
    c.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, user_name TEXT, text TEXT, image_url TEXT, emoji TEXT)")
    # STATEMENT: Score wali table
    c.execute("CREATE TABLE IF NOT EXISTS scores (id INTEGER PRIMARY KEY, user_email TEXT, game TEXT, score INTEGER, snake_color TEXT)")
    # STATEMENT: User wali table
    c.execute("CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, name TEXT, bio TEXT, profile_pic TEXT)")
    conn.commit()
    conn.close()

def save_message(data: dict):
    conn = sqlite3.connect("world.db")
    c = conn.cursor()
    c.execute("INSERT INTO messages (user_name, text, image_url, emoji) VALUES (?,?,?,?)", (data["user_name"], data["text"], data["image_url"], data["emoji"]))
    conn.commit(); conn.close()

def get_messages():
    conn = sqlite3.connect("world.db")
    c = conn.cursor()
    c.execute("SELECT * FROM messages ORDER BY id DESC LIMIT 100")
    rows = c.fetchall(); conn.close()
    return [{"id": r[0], "user_name": r[1], "text": r[2]} for r in rows]

def delete_all_messages():
    conn = sqlite3.connect("world.db")
    c = conn.cursor(); c.execute("DELETE FROM messages"); conn.commit(); conn.close()

def save_score(data: dict):
    conn = sqlite3.connect("world.db")
    c = conn.cursor(); c.execute("INSERT INTO scores (user_email, game, score, snake_color) VALUES (?,?,?,?)", (data["user_email"], data["game"], data["score"], data["snake_color"])); conn.commit(); conn.close()

def get_high_score(email: str, game: str):
    conn = sqlite3.connect("world.db")
    c = conn.cursor(); c.execute("SELECT MAX(score) FROM scores WHERE user_email=? AND game=?", (email, game)); r = c.fetchone(); conn.close()
    return r[0] or 0