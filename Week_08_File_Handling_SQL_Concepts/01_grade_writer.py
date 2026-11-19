"""
TASK: 01 Grade Writer 

# Purpose is to write a grade uploading program for csv files
Ask the user for student names and ages, with a keyword to stop.
Writes all entries to a .txt file and .csv file separately

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""
import csv

def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass


def getdata():
    data = []
    running = True
    while running:
        name = input("What is the students name. Hit enter to stop\n")
        if len(name) == 0:
            running = False
            continue
        grade = input("What grade did the student get. Hit enter to stop\n")
        if len(grade) == 0:
            running = False
            continue
        namegrade = name+":"+grade
        data.append(namegrade+"\n")
    return data

def uploadtxt(data):
    with open("Programming-Tasks-26-27-JosephBrown\\Week_08_File_Handling_SQL_Concepts\\grad.txt","a") as file:
        for i in data:
            current = i.split(":")
            info = current[0] + " " + current[1]
            file.write(info)

def uploadcsv(data):
    with open("Programming-Tasks-26-27-JosephBrown\\Week_08_File_Handling_SQL_Concepts\\Cgrad.csv","a") as CSVfile:
        writer = csv.writer(CSVfile)
        for i in data:
            current = i.split(":")
            info = current[0] + " " + current[1]
            writer.writerow(info)

if __name__ == "__main__":
    main()
    data = getdata()
    uploadtxt(data)
    uploadcsv(data)