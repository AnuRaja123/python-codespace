def find_largest_and_smallest_digits(num):
    # Convert the number to a string to easily access digits
    num_str = str(abs(num))  # Take absolute value to handle negative numbers
    largest_digit = int(num_str[0])
    smallest_digit = int(num_str[0])

    # Loop through each digit to find the largest and smallest
    for digit in num_str:
        digit = int(digit)
        if digit > largest_digit:
            largest_digit = digit
        if digit < smallest_digit:
            smallest_digit = digit
    
    return largest_digit, smallest_digit

# Input from the user
number = int(input("Enter a number: "))

# Find the largest and smallest digits
largest, smallest = find_largest_and_smallest_digits(number)

print(f"The largest digit is: {largest}")
print(f"The smallest digit is: {smallest}")