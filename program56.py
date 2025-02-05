def find_max_min(input_tuple):
    # Find the maximum and minimum elements in the tuple
    max_element = max(input_tuple)
    min_element = min(input_tuple)
    
    return max_element, min_element

# Test the function
my_tuple = (12, 45, 23, 67, 34, 89, 5)

# Find the maximum and minimum elements
max_element, min_element = find_max_min(my_tuple)

print(f"The maximum element in the tuple is: {max_element}")
print(f"The minimum element in the tuple is: {min_element}")
