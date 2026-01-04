import uuid
import networkx as nx
import matplotlib.pyplot as plt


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
    def __init__(self, key, color="skyblue"):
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
    
    # calculate children indices (heap property)
    left_index = 2 * index + 1
    right_index = 2 * index + 2
    
    # recursively build left and right subtrees
    node.left = build_heap_tree(heap_array, left_index)
    node.right = build_heap_tree(heap_array, right_index)
    
    # return built node
    return node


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


def draw_heap(heap_array, title="Бінарна купа"):
    """
    Visualizes binary heap as tree

    Parameters:
        heap_array(list): Array representation of binary heap
        title(str): Title for the visualization
        save_path(str): Path to save image

    Returns:
        bool: True if visualization created successfully, False otherwise.
    """
    # validation of input data
    if not heap_array:
        print("Помилка: масив купи порожній")
        return False
    
    # build tree from heap array
    root = build_heap_tree(heap_array)
    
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
        font_weight='bold'
    )
    plt.title(title, fontsize=14)
    plt.show()


def print_heap_info(heap_array):
    """
    Prints heap information

    Parameters:
        heap_array(list): Array representation of binary heap
    """
    print("=" * 50)
    print("ВІЗУАЛІЗАЦІЯ БІНАРНОЇ КУПИ")
    print("=" * 50)
    print(f"\nМасив купи: {heap_array}")
    print(f"Кількість елементів: {len(heap_array)}")
    print("\n" + "-" * 50)
    print("СТРУКТУРА КУПИ (індекси):")
    print("-" * 50)
    print("  Для вузла з індексом i:")
    print("    - Лівий нащадок:  2*i + 1")
    print("    - Правий нащадок: 2*i + 2")
    print("    - Батько:         (i - 1) // 2")
    print("-" * 50)


if __name__ == "__main__":
    # define binary heap as array (min-heap example)
    HEAP_ARRAY = [1, 3, 5, 7, 9, 11, 13]
    
    # print heap info
    print_heap_info(HEAP_ARRAY)
    
    # visualize heap
    draw_heap(HEAP_ARRAY, "Бінарна купа (min-heap)")
    