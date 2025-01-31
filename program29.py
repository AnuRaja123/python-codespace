def sum_of_digits(num):
    total = 0
    # Make the number positive to handle negative inputs
    num = abs(num)
    
    # Loop to sum the digits
    while num > 0:
        total += num % 10  # Add the last digit to total
        num //= 10  # Remove the last digit
    
    return total

# Input from the user
number = int(input("Enter a number: "))

# Calculate the sum of the digits
digit_sum = sum_of_digits(number)

print(f"The sum of the digits of {number} is: {digit_sum}")

