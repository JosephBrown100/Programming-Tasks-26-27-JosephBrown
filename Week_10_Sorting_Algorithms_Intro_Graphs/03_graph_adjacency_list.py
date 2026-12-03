"""
TASK: 03 Graph Adjacency List

# Please read https://www.w3schools.com/dsa/dsa_theory_graphs.php#:~:text=An%20Adjacency%20List%20has%20an,Array)%20with%20the%20vertex's%20edges.&text=and%20its%20adjacency%20list.,written%20right%20next%20to%20it.
Create adjacency list representation of a graph:
- Add nodes
- Add edges
- Print neighbours
- Store graph in a dictionary of lists

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

def main():
    # TODO: Write demonstration/testing code
    # If you want to delete all the code here and work just with a blank file go ahead, remember anything under the if __name__=="__main__":
    # will only run if this module is being run directly. So used this subprocedure to carry out testing if it is going to be an imported file.
    pass


class Graph:
    def __init__(self):
        self.graph = {}

    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, node1, node2):
        self.add_node(node1)
        self.add_node(node2) 
        if node2 not in self.graph[node1]:
            self.graph[node1].append(node2)
            if node1 != node2:    
                self.graph[node2].append(node1)

    def print_neighbour(self,node):
        if node in self.graph:
            print(F"neighbours of {node} are: {self.graph[node]}")
        else:
            print(F"{node} does not exist in graph")



if __name__ == "__main__":
    main()
    g = Graph()
    for node in ["a","b","c","d"]:
        g.add_node(node)

    g.add_edge("a","b")
    g.add_edge("a","c")
    g.add_edge("a","d")
    g.add_edge("b","b")
    g.add_edge("b","d")
    g.add_edge("c","b")
    g.add_edge("c","d")

    g.print_neighbour("a")
    g.print_neighbour("b")
    g.print_neighbour("c")
    g.print_neighbour("d")