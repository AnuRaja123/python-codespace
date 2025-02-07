# Function to calculate the power of a number
def calculate_power(base, exponent):
    return base ** exponent

# Input from user
base = float(input("Enter the base number: "))
exponent = int(input("Enter the exponent: "))

# Calling the function and displaying the result
result = calculate_power(base, exponent)
print(f"{base} raised to the power of {exponent} is: {result}")
