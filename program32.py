def reverse_string(s):
    return s[::-1]  # Using slicing to reverse the string

# Input from the user
input_string = input("Enter a string: ")

# Reverse the string
reversed_string = reverse_string(input_string)

# Output the reversed string
print(f"The reversed string is: {reversed_string}")
