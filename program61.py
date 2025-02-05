def print_dict_keys_values(input_dict):
    # Loop through the dictionary and print each key and its corresponding value
    for key, value in input_dict.items():
        print(f"Key: {key}, Value: {value}")

# Create a dictionary
my_dict = {
    "name": "John",
    "age": 25,
    "city": "New York",
    "profession": "Engineer"
}

# Call the function to print the keys and values
print("Dictionary keys and values:")
print_dict_keys_values(my_dict)
