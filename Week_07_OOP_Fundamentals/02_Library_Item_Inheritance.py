"""
TASK: 02 Library Item Inheritance

# This will require you understand how inheritance works
Base class: Item
Attributes: title, year
Subclasses:
- Book - add author attribute
- DVD - add director
Demonstrate polymorphism by iterating a list of mixed objects

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass


class Item:
    def __init__(self,title,year):
        self.title = title
        self.year = year
    
    def info(self):
        pass



class Book(Item):
    def __init__(self,title,year,author):
        super().__init__(title,year)
        self.author = author

    def info(self):
        print(F"Book title {self.title} Year of Publishing {self.year} Author {self.author}")

class DVD(Item):
    def __init__(self,title,year,director):
        super().__init__(title,year)
        self.director = director

    def info(self):
        print(F"Movie title {self.title} Year of release {self.year} Director {self.director}")
        



if __name__ == "__main__":
    main()
    book1 = Book("blue","1020","james")
    dvd1 = DVD("green","20202","john")
    for i in (book1, dvd1):
        i.info()