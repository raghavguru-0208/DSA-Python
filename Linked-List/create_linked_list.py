
# Create a Linked List using Python

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Create nodes
first = Node(10)
second = Node(20)
third = Node(30)

# Connect the nodes
first.next = second
second.next = third


# Traverse and display the linked list
current = first

print("Linked List:")

while current:
    print(current.data, end=" -> ")
    current = current.next

print("None")

