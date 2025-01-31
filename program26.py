def reverse_number(num):
    reversed_num = 0
    while num > 0:
        # Get the last digit
        digit = num % 10
        # Add it to the reversed number
        reversed_num = reversed_num * 10 + digit
        # Remove the last digit
        num = num // 10
    return reversed_num

# Input from the user
number = int(input("Enter a number: "))

# Reverse the number
reversed_num = reverse_number(number)

print(f"The reversed number is: {reversed_num}")
