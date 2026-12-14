# Class which represents a node in a singly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Class Implement all the operations of singly linked list
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # This function add the node at the beginning
    # This needs to handles two senarios/cases
    # 1) When list is empty
    # 2) List has some elements
    

new_node = Node(10)
print(new_node.data)  # Output: 10