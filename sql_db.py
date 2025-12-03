import sqlite3

# Create (or connect to) a database
conn = sqlite3.connect("my_database.db")

# Create a cursor
cursor = conn.cursor()

# Create a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE
)
""")

# Insert sample users
sample_users = [
    ("Alice", "alice@example.com"),
    ("Bob", "bob@example.com"),
    ("Charlie", "charlie@example.com"),
]

cursor.executemany("INSERT INTO users (name, email) VALUES (?, ?)", sample_users)

conn.commit()
conn.close()

print("Sample entries inserted!")

