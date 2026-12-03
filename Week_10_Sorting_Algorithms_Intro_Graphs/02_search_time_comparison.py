"""
TASK: 02 Search Time Comparison

# I would recommend creating a subprocedure for both of the function below, and store the results in a SQlite database for practice
Compare the performance of a search (no inbuilt functions) on a randomly generated list:
- Linear Search
- Binary Search
From list of sizes:
- 100
- 1000
- 5000
Then store the data after a series of samples, and compare performance in a .md file

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import time, random

def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass


def make_array(items):
    Data = []
    for i in range(items):
        Data.append(random.randint(1,20))
    return Data


def binary_search(data,value):
    start = time.perf_counter()
    data.sort()
    low, high =  0, len(data)-1
    try:
        while low <= high:
            med = low + (high-low)//2
            if data[med] == value:
                end = time.perf_counter()
                return (end - start)*1000000
            elif data[med] < value:
                low = med + 1
            else:
                high = med - 1
        end = time.perf_counter()
        return(end - start)*1000000 
    except:
        print("Target value is not in the list")

def linear_search(data, value):
    start = time.perf_counter()
    for i in range(len(data)):
        if data[i] == value:
            end = time.perf_counter()
            return(end - start)*1000000
    end = time.perf_counter()
    return(end - start)*1000000

def file_append(binary, linear):
    with open("Programming-Tasks-26-27-JosephBrown\\Week_10_Sorting_Algorithms_Intro_Graphs\\search_time.md", "w") as file:
        file.write(F"Binary Times: 100 vals - {binary[0]}um, 1000 vals - {binary[1]}um, 5000 vals - {binary[2]}um\n")
        file.write(F"Linear Times: 100 vals - {linear[0]}um, 1000 vals - {linear[1]}um, 5000 vals - {linear[2]}um\n")

if __name__ == "__main__":
    vals100 = make_array(100)
    vals1000 = make_array(1000)
    vals5000 = make_array(5000)
    val = int(input("enter the value to swarch for\n"))
    binary = []
    linear = []
    binary.append(linear_search(vals100, val))
    linear.append(linear_search(vals100, val))
    binary.append(linear_search(vals1000, val))        
    linear.append(linear_search(vals1000, val))
    binary.append(linear_search(vals5000, val))
    linear.append(linear_search(vals5000, val))
    file_append(binary,linear)