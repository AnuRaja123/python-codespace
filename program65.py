def sort_dict_by_keys(input_dict):
    # Use the sorted() function to sort the dictionary by keys
    sorted_dict = dict(sorted(input_dict.items()))
    return sorted_dict

# Test the function
my_dict = {
    "apple": 10,
    "banana": 5,
    "orange": 20,
    "mango": 15
}

# Sort the dictionary by keys
sorted_dict = sort_dict_by_keys(my_dict)

print("Sorted dictionary by keys:", sorted_dict)
