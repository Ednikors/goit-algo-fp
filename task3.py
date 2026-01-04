import heapq
import matplotlib.pyplot as plt
import networkx as nx


def create_graph():
    """
    Creates weighted graph as adjacency list

    Returns:
        dict: Graph represented as adjacency list with weights.
    """
    # graph structure: {vertex: [(neighbor, weight), ...]}
    graph = {
        'A': [('B', 2), ('C', 4)],
        'B': [('A', 2), ('C', 1), ('D', 7)],
        'C': [('A', 4), ('B', 1), ('D', 3), ('E', 5)],
        'D': [('B', 7), ('C', 3), ('E', 2), ('F', 3)],
        'E': [('C', 5), ('D', 2), ('F', 1)],
        'F': [('D', 3), ('E', 1)]
    }
    return graph


def dijkstra(graph, start_vertex):
    """
    Finds shortest paths from start vertex to all other vertices
    using Dijkstra algorithm with binary heap (priority queue)

    Parameters:
        graph(dict): Graph as adjacency list {vertex: [(neighbor, weight), ...]}
        start_vertex(str): Starting vertex for pathfinding

    Returns:
        tuple: (distances dict, previous vertices dict) or empty dicts if failed.
    """
    # validation of input data
    if start_vertex not in graph:
        print(f"Помилка: вершина '{start_vertex}' не існує в графі")
        return {}, {}
    
    # initialize distances with infinity for all vertices
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start_vertex] = 0
    
    # initialize previous vertices for path reconstruction
    previous = {vertex: None for vertex in graph}
    
    # binary heap (priority queue): [(distance, vertex), ...]
    priority_queue = [(0, start_vertex)]
    
    # set of visited vertices
    visited = set()
    
    # main algorithm loop
    while priority_queue:
        # extract vertex with minimum distance using heap
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        # skip if already visited
        if current_vertex in visited:
            continue
        
        # mark as visited
        visited.add(current_vertex)
        
        # process all neighbors
        for neighbor, weight in graph[current_vertex]:
            # calculate new distance through current vertex
            new_distance = current_distance + weight
            
            # update if found shorter path
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_vertex
                # add to heap for processing
                heapq.heappush(priority_queue, (new_distance, neighbor))
    
    # return results
    return distances, previous


def reconstruct_path(previous, start_vertex, end_vertex):
    """
    Reconstructs shortest path from start to end vertex

    Parameters:
        previous(dict): Dictionary of previous vertices
        start_vertex(str): Starting vertex
        end_vertex(str): Destination vertex

    Returns:
        list: Path as list of vertices or empty list if no path exists.
    """
    path = []
    current = end_vertex
    
    # traverse backwards from end to start
    while current is not None:
        path.append(current)
        current = previous[current]
    
    # reverse to get path from start to end
    path.reverse()
    
    # check if path is valid
    if path[0] == start_vertex:
        return path
    else:
        return []


def visualize_graph(graph, distances, start_vertex, save_path='dijkstra_graph.png'):
    """
    Visualizes graph with shortest distances

    Parameters:
        graph(dict): Graph as adjacency list
        distances(dict): Shortest distances from start vertex
        start_vertex(str): Starting vertex
        save_path(str): Path to save image
    """
    # create NetworkX graph
    G = nx.Graph()
    
    # add edges with weights
    for vertex, neighbors in graph.items():
        for neighbor, weight in neighbors:
            G.add_edge(vertex, neighbor, weight=weight)
    
    # create figure
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # set node positions
    pos = nx.spring_layout(G, seed=42)
    
    # draw nodes
    node_colors = ['lightgreen' if v == start_vertex else 'lightblue' for v in G.nodes()]
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=700, ax=ax)
    
    # draw edges
    nx.draw_networkx_edges(G, pos, width=2, alpha=0.6, ax=ax)
    
    # draw edge labels (weights)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10, ax=ax)
    
    # draw node labels with distances
    labels = {v: f"{v}\n(dist: {distances[v]})" for v in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=9, ax=ax)
    
    ax.set_title(f"Алгоритм Дейкстри: найкоротші шляхи від вершини '{start_vertex}'", fontsize=14)
    ax.axis('off')
    
    plt.show()


def print_results(graph, distances, previous, start_vertex):
    """
    Prints shortest paths results in formatted way

    Parameters:
        graph(dict): Graph as adjacency list
        distances(dict): Shortest distances from start vertex
        previous(dict): Previous vertices for path reconstruction
        start_vertex(str): Starting vertex
    """
    print("=" * 60)
    print("АЛГОРИТМ ДЕЙКСТРИ З БІНАРНОЮ КУПОЮ")
    print("=" * 60)
    
    print(f"\nПочаткова вершина: {start_vertex}")
    print("\n" + "-" * 60)
    print("НАЙКОРОТШІ ВІДСТАНІ:")
    print("-" * 60)
    
    for vertex in sorted(distances.keys()):
        if vertex != start_vertex:
            path = reconstruct_path(previous, start_vertex, vertex)
            path_str = " -> ".join(path)
            print(f"  {start_vertex} -> {vertex}: відстань = {distances[vertex]}")
            print(f"           шлях: {path_str}")
            print()
    
    print("-" * 60)
    print("СТРУКТУРА ГРАФА:")
    print("-" * 60)
    for vertex, neighbors in sorted(graph.items()):
        neighbors_str = ", ".join([f"{n}({w})" for n, w in neighbors])
        print(f"  {vertex}: {neighbors_str}")


if __name__ == "__main__":
    # create weighted graph
    graph = create_graph()
    
    # set starting vertex
    START_VERTEX = 'A'
    
    # run Dijkstra algorithm with binary heap
    distances, previous = dijkstra(graph, START_VERTEX)
    
    # check if algorithm succeeded
    if distances:
        # print results
        print_results(graph, distances, previous, START_VERTEX)
        
        # visualize graph
        visualize_graph(graph, distances, START_VERTEX)
        print("\n✅ Граф збережено: dijkstra_graph.png")
    else:
        print("Помилка: не вдалося виконати алгоритм")