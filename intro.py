import sqlite3

conn = sqlite3.connect("test.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, grade TEXT)")
conn.commit()

name = input("Enter the name : ")
grade = input("Enter the grade : ")
cursor.execute("INSERT INTO students (name,grade) VALUES (?,?)",(name,grade))
conn.commit()

cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.commit()
conn.close()
print("Database created")