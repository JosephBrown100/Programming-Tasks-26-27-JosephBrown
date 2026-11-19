"""
TASK: 03 Queue Simulation Oop

# Imagine this is a queue of buses on the bus stop screen
Create class Queue:
- enqueue(x)
- dequeue()
- peek()
- size()
- is_empty()
Carry out a simulation of supermarket queue behaviour.

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import random as r
import time as t

def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass

class queue:
    def __init__(self):
        self.queue = []

    def enqueue(self,value):
        self.queue.append(value)

    def dequeue(self):
        try:
            return(self.queue.pop(0))
        except:
            return("queue is empty")

    def peek(self):
        try:
            print(self.queue[0])
        except:
            print("queue is empty")
    
    def size(self):
        print(len(self.queue))

    def empty(self):
        return len(self.queue) == 0
        
    def print_queue(self):
        print(self.queue)
        
if __name__ == "__main__":
    main()
    till = queue()
    for i in range(300):
        wait_time = r.uniform(2,3.0)
        t.sleep(wait_time)
        
        action = r.randint(1,2)
        
        if action == 1:
            till.enqueue(r.randint(1,20))
            print("A new customer has joined the queue\n")
        
        else:
            
            if not till.empty():
                served = till.dequeue()
                print(F"Customer {served} was served and has left\n")
            
            else:
                print("queue is empty, cashier is waiting\n")
        
        print("current queue: ")
        till.print_queue()
        print("next in line: ")
        till.peek()
        print("_" * 30)

