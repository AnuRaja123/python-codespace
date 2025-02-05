# Define the function to calculate the factorial of a number
def factorial(number):
    if number == 0 or number == 1:
        return 1  # Base case: 0! and 1! are both 1
    else:
        return number * factorial(number - 1)  # Recursive case

# Test the function
num = 5
result = factorial(num)

print(f"The factorial of {num} is {result}")
