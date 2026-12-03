"""
TASK: 03 Simple Sql Crud

# Create Read Update Delete all with SQL
Have an SQLite table: students(id, name, score)
Implement:
- INSERT
- UPDATE
- DELETE
- SELECT
using Python

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import sqlite3


def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass

def insert():
    id = input("enter the ID of the student:\n")
    name = input("enter the name of the student:\n")
    score = int(input("What score did the student get:\n"))
    conn = sqlite3.connect("Programming-Tasks-26-27-JosephBrown\\Week_09_Modular_Programming_Simple_SQL_CRUD\\Students.sqli")
    cursor = conn.cursor()
    cursor.execute(F"INSERT INTO Students (id, name, score) VALUES ('{id}', '{name}', '{score}');")

def update(name):
    id = input("enter the ID of the student to update:\n")
    new_score = int(input("Enter the new score of the student"))
    with sqlite3.connect(name) as conn:
        cursor = conn.cursor()
        cursor.execute(F"UPDATE Students SET score = {new_score} WHERE id = {id}")
        conn.commit

def delete(name):
    id = input("enter the ID of the student to delete:\n")
    with sqlite3.connect(name) as conn:
        cursor = conn.cursor()
        cursor.execute(F"DELETE FROM Students WHERE id = {id}")
        conn.commit

def select(name):
    id = input("enter the ID of the student to show:\n")
    with sqlite3.connect(name) as conn:
        cursor = conn.cursor()
        cursor.execute(F"SELECT(*) FROM Students WHERE id = {id}")
        print(cursor.fetchall())

if __name__ == "__main__":
    main()
    name = "Programming-Tasks-26-27-JosephBrown\\Week_09_Modular_Programming_Simple_SQL_CRUD\\Students.sqli"
    insert()
    update(name)
    select(name)
    delete(name)