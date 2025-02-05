def join_strings(string_list):
    # Join the list of strings with an empty string as a separator
    return ''.join(string_list)

# Test the function
string_list = ["Hello", " ", "world", "!", " ", "How", " ", "are", " ", "you?"]
result = join_strings(string_list)

print("Joined string:", result)
