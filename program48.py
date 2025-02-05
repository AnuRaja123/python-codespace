def element_exists(input_list, element):
    # Use the 'in' keyword to check if the element is in the list
    return element in input_list

# Test the function
numbers = [12, 45, 23, 67, 34, 89]
element_to_check = 45
exists = element_exists(numbers, element_to_check)

if exists:
    print(f"The element {element_to_check} exists in the list.")
else:
    print(f"The element {element_to_check} does not exist in the list.")
