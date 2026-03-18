
import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
course TEXT,
score INTEGER
)
''')

cursor.execute("INSERT INTO students(name,course,score) VALUES('Alice','Math',85)")
cursor.execute("INSERT INTO students(name,course,score) VALUES('Bob','Computer Science',92)")
cursor.execute("INSERT INTO students(name,course,score) VALUES('John','Physics',78)")

conn.commit()
conn.close()

print("Database initialized with sample data.")
