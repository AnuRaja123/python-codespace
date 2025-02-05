def convert_tuple_to_list(input_tuple):
    # Convert the tuple to a list
    return list(input_tuple)

def convert_list_to_tuple(input_list):
    # Convert the list to a tuple
    return tuple(input_list)

# Test the functions
my_tuple = (12, 45, 23, 67)
my_list = [34, 89, 5]

# Convert tuple to list
tuple_to_list = convert_tuple_to_list(my_tuple)
print("Tuple to List:", tuple_to_list)

# Convert list to tuple
list_to_tuple = convert_list_to_tuple(my_list)
print("List to Tuple:", list_to_tuple)
