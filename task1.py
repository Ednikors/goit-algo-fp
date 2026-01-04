class Node:
    """
    Node in singly linked list

    Attributes:
        data: Value stored in node
        next: Reference to next node
    """
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """
    Singly linked list implementation

    Attributes:
        head: Reference to first node in list
    """
    def __init__(self):
        self.head = None

    def append(self, data):
        """
        Adds node to the end of list

        Parameters:
            data: Value to add to list
        """
        new_node = Node(data)
        # if list is empty, set new node as head
        if not self.head:
            self.head = new_node
            return
        # traverse to the end of list
        current = self.head
        while current.next:
            current = current.next
        # add new node at the end
        current.next = new_node

    def to_list(self):
        """
        Converts linked list to Python list

        Returns:
            list: Python list with all values from linked list.
        """
        result = []
        current = self.head
        # traverse and collect all values
        while current:
            result.append(current.data)
            current = current.next
        return result

    @staticmethod
    def from_list(data_list):
        """
        Creates linked list from Python list

        Parameters:
            data_list(list): Python list with values

        Returns:
            LinkedList: New linked list with values from input list.
        """
        linked_list = LinkedList()
        for item in data_list:
            linked_list.append(item)
        return linked_list


def reverse_list(head):
    """
    Reverses singly linked list by changing links between nodes

    Parameters:
        head(Node): Head of linked list to reverse

    Returns:
        Node: New head of reversed list.
    """
    # validation of input data
    if not head:
        return None
    
    prev = None
    current = head
    
    # traverse list and reverse links
    while current:
        next_node = current.next  # save next node
        current.next = prev       # reverse link
        prev = current            # move prev forward
        current = next_node       # move current forward
    
    # return new head (prev points to last node)
    return prev


def insertion_sort_list(head):
    """
    Sorts linked list using insertion sort algorithm

    Parameters:
        head(Node): Head of linked list to sort

    Returns:
        Node: Head of sorted list.
    """
    # validation of input data
    if not head or not head.next:
        return head
    
    # create dummy node to simplify insertion at beginning
    dummy = Node(0)
    dummy.next = head
    current = head
    
    # traverse list
    while current and current.next:
        # if current pair is sorted, move forward
        if current.data <= current.next.data:
            current = current.next
        else:
            # extract node to insert
            to_insert = current.next
            current.next = to_insert.next
            
            # find correct position for insertion
            prev = dummy
            while prev.next.data < to_insert.data:
                prev = prev.next
            
            # insert node at correct position
            to_insert.next = prev.next
            prev.next = to_insert
    
    # return head of sorted list
    return dummy.next


def merge_sorted_lists(head1, head2):
    """
    Merges two sorted linked lists into one sorted list

    Parameters:
        head1(Node): Head of first sorted list
        head2(Node): Head of second sorted list

    Returns:
        Node: Head of merged sorted list.
    """
    # create dummy node to simplify merging
    dummy = Node(0)
    tail = dummy
    
    # merge while both lists have nodes
    while head1 and head2:
        if head1.data <= head2.data:
            tail.next = head1
            head1 = head1.next
        else:
            tail.next = head2
            head2 = head2.next
        tail = tail.next
    
    # attach remaining nodes (if any)
    tail.next = head1 if head1 else head2
    
    # return head of merged list
    return dummy.next


def print_section(title, number):
    """
    Prints formatted section header

    Parameters:
        title(str): Section title
        number(int): Section number
    """
    print(f"\n{number}. {title}:")
    print("-" * 40)


if __name__ == "__main__":
    print("=" * 40)
    print("РОБОТА З ОДНОЗВ'ЯЗНИМ СПИСКОМ")
    print("=" * 40)
    
    # 1. Reversing linked list
    print_section("Реверсування списку", 1)
    list1 = LinkedList.from_list([1, 2, 3, 4, 5])
    print(f"  До:    {list1.to_list()}")
    list1.head = reverse_list(list1.head)
    print(f"  Після: {list1.to_list()}")
    
    # 2. Sorting linked list
    print_section("Сортування списку (insertion sort)", 2)
    list2 = LinkedList.from_list([4, 2, 1, 3, 5])
    print(f"  До:    {list2.to_list()}")
    list2.head = insertion_sort_list(list2.head)
    print(f"  Після: {list2.to_list()}")
    
    # 3. Merging two sorted lists
    print_section("Об'єднання двох відсортованих списків", 3)
    list3 = LinkedList.from_list([1, 3, 5])
    list4 = LinkedList.from_list([2, 4, 6])
    print(f"  Список 1:   {list3.to_list()}")
    print(f"  Список 2:   {list4.to_list()}")
    
    merged = LinkedList()
    merged.head = merge_sorted_lists(list3.head, list4.head)
    print(f"  Об'єднаний: {merged.to_list()}")
    
    print("\n" + "=" * 40)