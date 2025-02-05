def dict_to_lists(input_dict):
    # Convert the dictionary into two lists: one for keys and one for values
    keys_list = list(input_dict.keys())
    values_list = list(input_dict.values())
    return keys_list, values_list

# Test the function
my_dict = {
    "name": "John",
    "age": 25,
    "city": "New York",
    "profession": "Engineer"
}

# Convert the dictionary to two lists
keys, values = dict_to_lists(my_dict)

print("Keys list:", keys)
print("Values list:", values)
