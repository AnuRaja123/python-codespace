def sort_dict_by_values(input_dict):
    # Use the sorted() function to sort the dictionary by values
    sorted_dict = dict(sorted(input_dict.items(), key=lambda item: item[1]))
    return sorted_dict

# Test the function
my_dict = {
    "apple": 10,
    "banana": 5,
    "orange": 20,
    "mango": 15
}

# Sort the dictionary by values
sorted_dict = sort_dict_by_values(my_dict)

print("Sorted dictionary by values:", sorted_dict)
