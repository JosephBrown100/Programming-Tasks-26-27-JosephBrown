"""
TASK: 02 File-Backed Address Book

# Storing contacts in a JSON file.
Supports:
- Add
- Delete
- Update
- Show all
Upload the JSON file to Git

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import json 

def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass


def add(name):
    person = input("whats the name\n")
    phone_number = (input("whats the person's number\n"))
    email = (input("whats the person's email\n"))
        
    new_item = {
        "name" : person,
        "price" : phone_number,
        "quantity" : email
        }
    
    with open(name, 'a') as file:
        json.dump(new_item, file)

def delete(name):
    person = input("Who do you want to delete from your contacts:\n")
    with open(name, 'r') as file:
        data = json.load(file)
        data.pop(person, None)
    with open(name, 'w') as file:
        json.dump(data)

def update(name):
    person = input("Who do you want to update from your contacts:\n")
    with open(name, 'r') as file:
        data = json.load(file)
        data.pop(person, None)
    with open(name, 'w') as file:
        json.dump(data)
    phone_number = (input("whats the person's number\n"))
    email = (input("whats the person's email\n"))
            
    new_item = {
        "name" : person,
        "price" : phone_number,
        "quantity" : email
        }
        
    with open(name, 'a') as file:
        json.dump(new_item, file)

def read_all(name):
    with open(name, 'r') as file:
        data = json.load(file)
        print(data)


if __name__ == "__main__":
    main()
    name = "Programming-Tasks-26-27-JosephBrown\\Week_09_Modular_Programming_Simple_SQL_CRUD\\contact00.json"
    add(name)
    read_all(name)
    update(name)
    read_all(name)
    delete(name)
    read_all(name)