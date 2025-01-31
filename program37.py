def remove_spaces(s):
    return s.replace(" ", "")  # Replace all spaces with an empty string

# Input from the user
input_string = input("Enter a string: ")

# Remove spaces from the string
no_spaces_string = remove_spaces(input_string)

# Output the string without spaces
print(f"String without spaces: {no_spaces_string}")
