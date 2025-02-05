def count_occurrences(input_tuple, element):
    # Use the count() method to count occurrences of the element in the tuple
    return input_tuple.count(element)

# Create a tuple
my_tuple = (12, 45, 23, 67, 34, 12, 89, 12)

# Test the function
element_to_count = 12
count_result = count_occurrences(my_tuple, element_to_count)

print(f"The element {element_to_count} appears {count_result} times in the tuple.")
