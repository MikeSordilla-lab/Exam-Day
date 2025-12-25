# Graph In Python

graph = {           # Define a Dictionary Containing Key as vertice or nodes and Value as neighbor
    'a': ['b', 'c'],
    'b': ['a'],
    'c': ['a', 'b'],
}
def get_graph():    # Function use to print the node's and its neighbor
    for node, neighbors in graph.items():
        print(f"{node} → {neighbors}")

def add_node(node): # Function use to add a node in the graph with one parameter or argument needed
    if node not in graph:
        graph[node] = []

def get_neighbor(node): # Function use to get the neighbor of a node need one positional argument which is a node to return it's neighbor
    return graph.get(node, [])

def add_neighbor(node1, node2): # Function to add a neighbor to an existing node or use to create a node with its neighbor
    add_node(node1)
    add_node(node2)
    if node2 not in graph[node1]:
        graph[node1].append(node2)
    if node1 not in graph[node2]:
        graph[node2].append(node1)

def get_edges():    # Function use to get the edge's within the graph
    edges = set()
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            edge = tuple(sorted((node, neighbor)))
            edges.add(edge)
    list(edges)
    print("Edges in the graph:")
    for edge in edges:
        print(f"({edge[0]}, {edge[1]})")

get_graph() # Call the function get_graph()

add_node('d')   # Use to call the function add_node()
add_neighbor('d','f')   # Use to call the function add_neighbor()
add_neighbor('a','e')   # Use to call the function add neighbor() twice

print("Neighbor of 'a':", get_neighbor("a")) # Print the neighbor with the use of function get_neighbor()

get_edges() # Call the function get_edges()
get_graph() # Call the function get_graph()
