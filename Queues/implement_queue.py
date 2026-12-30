
# Implement a Queue using Python

queue = []

# Add elements to the queue
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue after adding elements:", queue)

# Remove the first element
removed = queue.pop(0)

print("Removed element:", removed)
print("Queue after removing:", queue)

# View the front element
print("Front element:", queue[0])

# Check if the queue is empty
print("Is queue empty?", len(queue) == 0)
