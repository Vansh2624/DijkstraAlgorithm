from dijkstar import Graph, find_path
import networkx as nx
import matplotlib.pyplot as plt
my_map = Graph()          
draw_graph = nx.Graph()   
print("\nNodes will be denoted as A B C D...{depends on your no of nodes!!}")
n = int(input("Enter No of total nodes: "))
e = int(input("Enter no of edges: "))
print("\n__Enter__Edge__Below__{eg [ A B 4 ]}___\n")
for i in range(e):
    user_input = input(f"Edge {i+1}: ").strip()
    source, destination, weight = user_input.split()
    weight = int(weight)
    my_map.add_edge(source, destination, weight)
    draw_graph.add_edge(source, destination, weight=weight)

print("\n___Calculate_shortest_path___\n")

start = input("Enter start node: ")
End = input("Enter ending node: ")

print("\n__Finding_Route__\n")

try:
    shortest_path = find_path(my_map, start, End)
    path_nodes=shortest_path.nodes
    path_edges = list(zip(path_nodes[:-1], path_nodes[1:]))
    plt.figure(figsize=(8, 6))
    pos = nx.spring_layout(draw_graph, seed=42)
    nx.draw_networkx_nodes(draw_graph, pos, node_size=700, node_color="skyblue")
    nx.draw_networkx_edges(draw_graph, pos)
    nx.draw_networkx_labels(draw_graph, pos, font_size=12)
    edge_labels = nx.get_edge_attributes(draw_graph, 'weight')
    nx.draw_networkx_edge_labels(draw_graph, pos, edge_labels=edge_labels)
    nx.draw_networkx_edges(draw_graph,pos,edgelist=path_edges,edge_color="#FF0000",width=2.5)
    plt.title("Graph")
    plt.axis("off")
    plt.show()
    print(f"Path found : {shortest_path.nodes}")
    print(f"Path Cost : {shortest_path.total_cost}")
except Exception:
    print("\nRoute not available!!")


