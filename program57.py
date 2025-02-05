def element_exists(input_tuple, element):
    # Use the 'in' keyword to check if the element is in the tuple
    return element in input_tuple

# Test the function
my_tuple = (12, 45, 23, 67, 34, 89)
element_to_check = 45

# Check if the element exists
exists = element_exists(my_tuple, element_to_check)

if exists:
    print(f"The element {element_to_check} exists in the tuple.")
else:
    print(f"The element {element_to_check} does not exist in the tuple.")
