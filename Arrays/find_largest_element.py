
arr = [12, 45, 23, 67, 34, 89, 10]

largest = arr[0]

for num in arr:
    if num > largest:
        largest = num

print("Largest Element:", largest)
