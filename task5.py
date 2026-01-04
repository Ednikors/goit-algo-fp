import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    """
    Node in binary tree

    Attributes:
        val: Value stored in node
        left: Reference to left child
        right: Reference to right child
        color: Node color for visualization
        id: Unique identifier for node
    """
    def __init__(self, key, color="#000000"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def build_heap_tree(heap_array, index=0):
    """
    Builds binary tree from heap array representation

    Parameters:
        heap_array(list): Array representation of binary heap
        index(int): Current index in array (default 0 for root)

    Returns:
        Node: Root node of built tree or None if index out of bounds.
    """
    # validation of input data
    if index >= len(heap_array):
        return None
    
    # create node for current index
    node = Node(heap_array[index])
    
    # calculate children indices
    left_index = 2 * index + 1
    right_index = 2 * index + 2
    
    # recursively build left and right subtrees
    node.left = build_heap_tree(heap_array, left_index)
    node.right = build_heap_tree(heap_array, right_index)
    
    # return built node
    return node


def generate_color(step, total_steps):
    """
    Generates color from dark to light based on step

    Parameters:
        step(int): Current step number (0-based)
        total_steps(int): Total number of steps

    Returns:
        str: Hex color string (e.g., '#1296F0').
    """
    # calculate intensity (from dark to light)
    # start from darker shade (30) to lighter (230)
    intensity = int(30 + (200 * step / max(total_steps - 1, 1)))
    
    # create blue-based gradient (dark blue to light blue)
    r = int(intensity * 0.2)
    g = int(intensity * 0.5)
    b = intensity
    
    # format as hex color
    return f"#{r:02X}{g:02X}{b:02X}"


def count_nodes(root):
    """
    Counts total number of nodes in tree

    Parameters:
        root(Node): Root node of tree

    Returns:
        int: Total number of nodes.
    """
    if not root:
        return 0
    
    count = 0
    queue = deque([root])
    
    while queue:
        node = queue.popleft()
        count += 1
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return count


def dfs_traversal(root):
    """
    Performs Depth-First Search traversal using STACK

    Parameters:
        root(Node): Root node of tree

    Returns:
        list: List of nodes in DFS order.
    """
    # validation of input data
    if not root:
        return []
    
    traversal_order = []
    
    # use STACK for DFS (LIFO - Last In First Out)
    stack = [root]
    
    while stack:
        # pop from stack (LIFO)
        node = stack.pop()
        traversal_order.append(node)
        
        # add right first, then left (so left is processed first)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return traversal_order


def bfs_traversal(root):
    """
    Performs Breadth-First Search traversal using QUEUE

    Parameters:
        root(Node): Root node of tree

    Returns:
        list: List of nodes in BFS order.
    """
    # validation of input data
    if not root:
        return []
    
    traversal_order = []
    
    # use QUEUE for BFS (FIFO - First In First Out)
    queue = deque([root])
    
    while queue:
        # dequeue from front (FIFO)
        node = queue.popleft()
        traversal_order.append(node)
        
        # add left first, then right
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return traversal_order


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Adds edges to graph recursively

    Parameters:
        graph: NetworkX graph object
        node(Node): Current node
        pos(dict): Dictionary of node positions
        x(float): Current x coordinate
        y(float): Current y coordinate
        layer(int): Current layer depth

    Returns:
        graph: Updated graph with edges.
    """
    if node is not None:
        # add node with its properties
        graph.add_node(node.id, color=node.color, label=node.val)
        
        # process left child
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        
        # process right child
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    
    return graph


def visualize_traversal(root, traversal_order, title, save_path):
    """
    Visualizes tree with colored nodes based on traversal order

    Parameters:
        root(Node): Root node of tree
        traversal_order(list): List of nodes in traversal order
        title(str): Title for visualization
        save_path(str): Path to save image

    Returns:
        bool: True if visualization created successfully.
    """
    # assign colors based on traversal order
    total_steps = len(traversal_order)
    for step, node in enumerate(traversal_order):
        node.color = generate_color(step, total_steps)
    
    # create directed graph
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    
    # add edges to graph
    add_edges(tree, root, pos)
    
    # extract colors and labels
    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}
    
    # create figure
    plt.figure(figsize=(10, 6))
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
        font_size=12,
        font_weight='bold',
        font_color='white'
    )
    plt.title(title, fontsize=14)
    
    # add legend with traversal order
    order_text = " → ".join([str(node.val) for node in traversal_order])
    plt.figtext(0.5, 0.02, f"Порядок обходу: {order_text}", 
                ha='center', fontsize=10, style='italic')
    
    plt.show()
    
    return True


def print_traversal_info(traversal_name, traversal_order, data_structure):
    """
    Prints traversal information

    Parameters:
        traversal_name(str): Name of traversal algorithm
        traversal_order(list): List of nodes in traversal order
        data_structure(str): Data structure used (stack/queue)
    """
    print(f"\n{traversal_name}:")
    print(f"  Структура даних: {data_structure}")
    order_str = " → ".join([str(node.val) for node in traversal_order])
    print(f"  Порядок обходу: {order_str}")


if __name__ == "__main__":
    print("=" * 60)
    print("ВІЗУАЛІЗАЦІЯ ОБХОДУ БІНАРНОГО ДЕРЕВА")
    print("=" * 60)
    
    # define binary heap as array
    HEAP_ARRAY = [1, 3, 5, 7, 9, 11, 13]
    print(f"\nМасив дерева: {HEAP_ARRAY}")
    
    # build tree for DFS
    root_dfs = build_heap_tree(HEAP_ARRAY)
    
    # perform DFS traversal using STACK
    dfs_order = dfs_traversal(root_dfs)
    print_traversal_info("DFS (обхід у глибину)", dfs_order, "СТЕК (Stack)")
    
    # visualize DFS
    visualize_traversal(root_dfs, dfs_order, 
                           "DFS - Обхід у глибину (Stack)", "dfs_traversal.png")
    
    # build NEW tree for BFS (to reset colors)
    root_bfs = build_heap_tree(HEAP_ARRAY)
    
    # perform BFS traversal using QUEUE
    bfs_order = bfs_traversal(root_bfs)
    print_traversal_info("BFS (обхід у ширину)", bfs_order, "ЧЕРГА (Queue)")
    
    # visualize BFS
    visualize_traversal(root_bfs, bfs_order, 
                           "BFS - Обхід у ширину (Queue)", "bfs_traversal.png")
    
    print("\n" + "-" * 60)
    print("ПОЯСНЕННЯ:")
    print("-" * 60)
    print("  DFS (Stack): Йде вглиб - спочатку обходить всю ліву гілку,")
    print("               потім повертається і йде в праву.")
    print("  BFS (Queue): Йде в ширину - обходить рівень за рівнем,")
    print("               зліва направо.")
    print("  Кольори:     Від темного (початок) до світлого (кінець).")
    print("=" * 60)