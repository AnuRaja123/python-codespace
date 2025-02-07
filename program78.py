# Function to find the Greatest Common Divisor (GCD) using recursion
def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)

# Input from user
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Find the GCD
result = gcd(num1, num2)

# Display the result
print(f"The Greatest Common Divisor (GCD) of {num1} and {num2} is: {result}")
