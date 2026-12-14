class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

first_node = Node(10)
second_node = Node(20)
third_node = Node(30)

first_node.next = second_node
second_node.next = third_node

new_node = Node(15)
new_node.next = first_node.next
first_node.next = new_node

first_node.next = first_node.next.next



print(first_node.data)  # Output: 10
print(first_node.next.data)  # Output: 20
print(first_node.next.next.data)  # Output: 30

