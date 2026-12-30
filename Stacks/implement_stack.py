
# Implement a Stack using Python

stack = []

# Push elements into the stack
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack after pushing:", stack)

# Pop an element from the stack
removed = stack.pop()

print("Removed element:", removed)
print("Stack after popping:", stack)

# View the top element
print("Top element:", stack[-1])

# Check if the stack is empty
print("Is stack empty?", len(stack) == 0)
