import tkinter as tk
from tkinter import messagebox
from dijkstar import Graph, find_path
import networkx as nx
import matplotlib.pyplot as plt

# Initialize graphs
my_map = Graph()          
draw_graph = nx.Graph()  

root = tk.Tk()
root.title("Dijkstra Visualizer")
root.geometry("550x600") # Slightly increased height for better layout spacing
root.configure(bg="#006AFF")

# Nodes
label_nodes = tk.Label(root, text="Number of Nodes (NUMBER ONLY):", bg="white")
label_nodes.grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_nodes = tk.Entry(root)
entry_nodes.grid(row=0, column=1, padx=10, pady=10)

# Edges 
label_edge = tk.Label(root, text="Enter Edge (source dest weight):", bg="white")
label_edge.grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry_edges = tk.Entry(root, width=20)
entry_edges.grid(row=1, column=1, padx=10, pady=10)

def add_edge():
    userinput = entry_edges.get().strip()
    if not userinput:
        messagebox.showwarning("Warning", "Edge entry cannot be empty!")
        return
    try:
        source, destination, weight = userinput.split()
        weight = int(weight)
        my_map.add_edge(source, destination, weight)  
        my_map.add_edge(destination, source, weight) 
            
        draw_graph.add_edge(source, destination, weight=weight)
        
        edge_display.config(state=tk.NORMAL)
        edge_display.insert(tk.END, f" Edge: {source} ↔ {destination} (wt: {weight})\n")
        edge_display.config(state=tk.DISABLED)
        
        entry_edges.delete(0, tk.END)
        print(f"Added edge: {source} -> {destination} ({weight})")
    except ValueError:
        messagebox.showerror("Error", "Please format entry as: node1 node2 weight\nExample: A B 5")

# Edge button
btn = tk.Button(root, text='Add edge', command=add_edge, width=10)
btn.grid(row=1, column=2, padx=10, pady=10)

# Separation Line
tk.Frame(root, height=2, bd=1, relief="sunken").grid(row=2, column=0, columnspan=3, sticky="we", pady=10)


graph_frame = tk.Frame(root, width=250, height=120, bg='lightblue')
graph_frame.grid(row=3, column=0, columnspan=3, pady=10)
graph_frame.grid_propagate(False) # Prevents the box from shrinking/growing


edge_display = tk.Text(graph_frame, bg='lightblue', bd=0, font=('Helvetica', 10))
edge_display.pack(fill="both", expand=True, padx=5, pady=5)
edge_display.insert(tk.END, " Added Edges List:\n -------------------\n")
edge_display.config(state=tk.DISABLED) # Make it read-only initially

tk.Label(root, text="Start Node :", bg="white").grid(row=4, column=0, padx=10, pady=10, sticky="w")
start_entry = tk.Entry(root)
start_entry.grid(row=4, column=1, padx=10, pady=10)

tk.Label(root, text="End Node :", bg="white").grid(row=5, column=0, padx=10, pady=10, sticky="w")
end_entry = tk.Entry(root)
end_entry.grid(row=5, column=1, padx=10, pady=10)

def find_and_plot_path():
    start = start_entry.get().strip()
    end = end_entry.get().strip()
    
    if not start or not end:
        messagebox.showwarning("Warning", "Please enter both Start and End nodes.")
        return

    print("\n__Finding_Route__\n")
    
    try:
        shortest_path_result = find_path(my_map, start, end)
        path_nodes = shortest_path_result.nodes 
        path_edges = list(zip(path_nodes[:-1], path_nodes[1:]))
        
        path_edges_to_draw = [
            (u, v) for u, v in draw_graph.edges 
            if (u, v) in path_edges or (v, u) in path_edges
        ]

        plt.figure(figsize=(8, 6))
        pos = nx.spring_layout(draw_graph, seed=42)
        
        nx.draw_networkx_nodes(draw_graph, pos, node_size=700, node_color="skyblue")
        nx.draw_networkx_edges(draw_graph, pos, edge_color="gray", width=1.5)
        nx.draw_networkx_labels(draw_graph, pos, font_size=12, font_weight="bold")
        
        edge_labels = nx.get_edge_attributes(draw_graph, 'weight')
        nx.draw_networkx_edge_labels(draw_graph, pos, edge_labels=edge_labels)
        
        nx.draw_networkx_nodes(draw_graph, pos, nodelist=path_nodes, node_size=700, node_color="#FF4500")
        nx.draw_networkx_edges(draw_graph, pos, edgelist=path_edges_to_draw, edge_color="#FF0000", width=3.0)
        
        plt.title(f"Shortest Path from {start} to {end}")
        plt.axis("off")
        
        print(f"Path found : {path_nodes}")
        print(f"Path Cost  : {shortest_path_result.total_cost}")
        
        plt.show()

    except Exception as e:
        print(f"Debug Error: {e}")
        messagebox.showerror("Error", f"Route not available from '{start}' to '{end}'!!")

route_btn = tk.Button(
    root, 
    text='Find Route', 
    command=find_and_plot_path, 
    bg="#4CAF50", 
    fg="white", 
    font=('Helvetica', 10, 'bold'),
    width=12, 
    height=2
)
route_btn.grid(row=6, column=1, padx=10, pady=20)

root.mainloop()