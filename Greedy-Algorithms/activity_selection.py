
# Activity Selection using Greedy Algorithm

activities = [
    (1, 3),
    (2, 5),
    (4, 6),
    (6, 8),
    (5, 9)
]

# Sort activities by ending time
activities.sort(key=lambda x: x[1])

selected = []

last_end_time = 0

for start, end in activities:

    if start >= last_end_time:
        selected.append((start, end))
        last_end_time = end

print("Selected Activities:", selected)
print("Total Activities:", len(selected))
