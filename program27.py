def count_digits(num):
    # Convert the number to a string and count the length
    return len(str(abs(num)))  # abs() ensures we don't count the negative sign

# Input from the user
number = int(input("Enter a number: "))

# Count the digits in the number
digit_count = count_digits(number)

print(f"The number {number} has {digit_count} digits.")
