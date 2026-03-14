import sqlite3

conn = sqlite3.connect("test.db")
cursor = conn.cursor()

name = input("Enter the name to be deleted: ")
cursor.execute("DELETE FROM students WHERE name = ?",(name,))
conn.commit()

conn.close()
print(f"{name} has been deleted")