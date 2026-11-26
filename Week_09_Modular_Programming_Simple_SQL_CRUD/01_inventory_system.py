"""
TASK: 01 Inventory System

# This is all working around an SQLite database with a single table, all module relate to this function
Modules:
- input record module
- Caluclate averages module
- display data module
- file storage module (save as an excel file or new database)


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

def add_record():
    id = 4
    name = input("enter the name of the item:\n")
    amount = input("how many items are there:\n")
    price = input ("what is the cost of the item:\n")
    conn = sqlite3.connect("Programming-Tasks-26-27-JosephBrown\\Week_09_Modular_Programming_Simple_SQL_CRUD\\Inventory.sqli")
    cursor = conn.cursor()
    cursor.execute(F"INSERT INTO Tasks (id, name, amount, price) VALUES ('{id}', '{name}', '{amount}', '{price}');")
    id += 1

def calc_avg():
    total = 0
    count = 0
    conn = sqlite3.connect("Programming-Tasks-26-27-JosephBrown\\Week_09_Modular_Programming_Simple_SQL_CRUD\\Inventory.sqli")
    cursor = conn.cursor()
    cursor.execute("SELECT price(*) FROM Inventory")
    data = cursor.fetchall()
    for item in data:
        total += item 
        count += 1
    print(total/count)

def display_all():
    conn = sqlite3.connect("Programming-Tasks-26-27-JosephBrown\\Week_09_Modular_Programming_Simple_SQL_CRUD\\Inventory.sqli")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Tasks")
    data = cursor.fetchall()
    for item in data:
        print(item)

def save_file(source_db='Inventory.sqli'):
    name = ("Enter new database name:") + ".db"
    source_conn = sqlite3.connect(source_db)
    dest_conn = sqlite3.connect(name)
    with dest_conn:
        source_conn.backup(dest_conn)
    dest_conn.close()
    source_conn.close()




if __name__ == "__main__":
    main()
    add_record()
    calc_avg()
    display_all()
    save_file()