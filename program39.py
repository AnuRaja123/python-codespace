def count_words(input_string):
    # Split the string into words based on whitespace
    words = input_string.split()
    # Return the list of words and the count
    return words, len(words)

# Test the function
test_string = "This is an example string with several words."
words, word_count = count_words(test_string)

print("Words:", words)
print("Number of words:", word_count)
