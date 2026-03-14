import sqlite3

conn = sqlite3.connect("test.db")
cursor = conn.cursor()

name = input("Enter name to update: ")
grade = input("Enter grade to update: ").upper()

cursor.execute("UPDATE students SET grade = ? WHERE name = ?",(grade,name))
conn.commit()
conn.close()

print(f"{name}'s grade has been updated to {grade}")