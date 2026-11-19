"""
TASK: 02 Csv Product Loader

# Create a CSV file via Excel which contains a list of random objects and prices
Load products from a CSV into objects and print:
- highest price
- average price
- most common category

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import csv

items = []


def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass


class Item:
    def __init__(self,name,price,category):
        self.name = name
        self.price = price 
        self.category = category

def read_csv():
    with open("Programming-Tasks-26-27-JosephBrown\\Week_08_File_Handling_SQL_Concepts\\Book1.csv","r") as file:
        reading = csv.reader(file)
        for row in reading:
            item = Item(row[0],float(row[1]),row[2])
            items.append(item)
    print(items)
    return items

def high_and_avg(items):
    highest_price = ""
    price_of_highest = 0
    total = 0
    miscel = 0
    game = 0 
    fruit = 0
    for i in items:
        total += i.price
        if price_of_highest < i.price:
            highest_price = str(i.price)
        if i.category == "miscellaneous":
            miscel += 1
        if i.category == "game":
            game += 1
        if i.category == "fruit":
            fruit += 1
    avg = total/len(items)
    if miscel > game and miscel > fruit:
        return highest_price, avg, miscel
    elif game > miscel and game > fruit:
        return highest_price, avg, game
    elif fruit > miscel and fruit > game:
        return highest_price, avg, fruit
    

        
        



if __name__ == "__main__":
    main()
    items = read_csv()
    highest, avg, category = high_and_avg(items)
    print("the highest price is: ",highest)
    print("the average is: ",round(avg,3))
    print("the most often occuring category is: ", category)