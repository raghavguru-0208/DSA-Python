
arr = [10, 20, 30, 20, 40, 10, 50]

unique_arr = []

for num in arr:
    if num not in unique_arr:
        unique_arr.append(num)

print("Original Array:", arr)
print("Array without duplicates:", unique_arr)
