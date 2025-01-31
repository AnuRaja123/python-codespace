def capitalize_words(s):
    # Split the string into words, capitalize each word, and join them back into a string
    return ' '.join(word.capitalize() for word in s.split())

# Input from the user
input_string = input("Enter a string: ")

# Capitalize the first letter of each word
capitalized_string = capitalize_words(input_string)

# Output the capitalized string
print(f"Capitalized string: {capitalized_string}")
