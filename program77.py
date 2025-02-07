# Recursive function to find the Fibonacci number
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Input from user
num_terms = int(input("Enter the number of terms in the Fibonacci sequence: "))

# Display the Fibonacci sequence
print("Fibonacci sequence:")
for i in range(num_terms):
    print(fibonacci(i), end=" ")
