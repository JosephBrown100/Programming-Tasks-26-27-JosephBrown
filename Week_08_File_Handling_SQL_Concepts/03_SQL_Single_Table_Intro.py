"""
TASK: 03 Sql Single Table Intro

# You will need to visit https://www.w3schools.com/python/ref_module_sqlite3.asp
Provide an SQLite database with one table- Tasks:
- Connect using Python sqlite3 import
- Run simple SELECT queries
- Insert new records
- Display table in formatted text output

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""
import sqlite3

conn = sqlite3.connect("Programming-Tasks-26-27-JosephBrown\\Week_08_File_Handling_SQL_Concepts\\file.sqli")
cursor = conn.cursor()
cursor.execute("SELECT name FROM Tasks")
print(cursor.fetchall())
cursor.execute("SELECT count(*) AS owner FROM Tasks")
print(cursor.fetchall())

cursor.execute("INSERT INTO Tasks (id, name, owner) VALUES (4, 'guitar practice', 'Bob');")
conn.commit()

cursor.execute("SELECT * FROM Tasks")
data = cursor.fetchall()
for item in data:
    print(item)

conn.close()

def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass


if __name__ == "__main__":
    main()
