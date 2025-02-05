def remove_duplicates(input_list):
    # Convert the list to a set to remove duplicates, then convert it back to a list
    return list(set(input_list))

# Test the function
numbers = [12, 45, 23, 67, 34, 12, 89, 45, 12]
result = remove_duplicates(numbers)

print("List after removing duplicates:", result)
