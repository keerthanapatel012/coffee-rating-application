import sqlite3

conn = sqlite3.connect("coffee.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS coffee(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    votes INTEGER
)
""")

cursor.execute("INSERT INTO coffee(name,votes) VALUES('Cold Coffee',0)")
cursor.execute("INSERT INTO coffee(name,votes) VALUES('Cappuccino',0)")
cursor.execute("INSERT INTO coffee(name,votes) VALUES('Espresso',0)")
cursor.execute("INSERT INTO coffee(name,votes) VALUES('Latte',0)")
cursor.execute("INSERT INTO coffee(name,votes) VALUES('Mocha',0)")

conn.commit()
conn.close()

print("Database Created")