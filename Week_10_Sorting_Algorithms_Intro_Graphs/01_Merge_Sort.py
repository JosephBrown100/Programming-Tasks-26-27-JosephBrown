"""
TASK: 01 Merge Sort

# Bubble Sort
Implement Bubble Sort:
- Do not use built-in sort()
- Count swaps

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass


def merge_sort(array):
    if len(array) <= 1:
        return array, 0
    middle = len(array) // 2
    leftside = array[:middle]
    rightside = array[middle:]
    sortedL, swapsL = merge_sort(leftside)
    sortedR, swapsR = merge_sort(rightside)

    return merge_arrays(sortedL,sortedR, swapsL + swapsR)

def merge_arrays(left,right,swaps):
    answer = []
    i, j = 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            answer.append(left[i])
            i += 1
        else:
            answer.append(right[j])
            j += 1
            swaps += len(left) - i
    answer.extend(left[i:])
    answer.extend(right[j:])
    return answer, swaps

if __name__ == "__main__":
    main()
    mylist = [12,11,10,9,8,7,6,5,4,3,2,1,0]
    sortedlist, swaps = merge_sort(mylist)
    print(F"The sorted list is: {sortedlist}, and the number of swaps was: {swaps}")