
# Implement Disjoint Set Union (DSU)

parent = [0, 1, 2, 3, 4]

# Find the parent of an element
def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])

    return parent[x]


# Combine two groups
def union(a, b):
    root_a = find(a)
    root_b = find(b)

    if root_a != root_b:
        parent[root_b] = root_a


# Perform union operations
union(1, 2)
union(3, 4)

# Check whether elements belong to the same group
print("Are 1 and 2 connected?", find(1) == find(2))
print("Are 1 and 3 connected?", find(1) == find(3))

# Display the parent array
print("Parent Array:", parent)
