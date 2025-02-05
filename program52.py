def find_element_index(input_tuple, element):
    # Check if the element exists in the tuple
    if element in input_tuple:
        return input_tuple.index(element)  # Return the index of the element
    else:
        return -1  # Return -1 if the element is not found

# Create a tuple
my_tuple = (12, 45, 23, 67, 34)

# Test the function
element_to_find = 67
index = find_element_index(my_tuple, element_to_find)

if index != -1:
    print(f"The element {element_to_find} is found at index {index}.")
else:
    print(f"The element {element_to_find} is not found in the tuple.")
