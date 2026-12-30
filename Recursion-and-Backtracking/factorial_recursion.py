
# Factorial using Recursion

def factorial(n):

    # Base case
    if n == 0 or n == 1:
        return 1

    # Recursive call
    else:
        return n * factorial(n - 1)


num = 5

result = factorial(num)

print("Factorial of", num, "is:", result)
