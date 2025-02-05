def key_exists(input_dict, key):
    # Use the 'in' keyword to check if the key exists in the dictionary
    return key in input_dict

# Test the function
my_dict = {
    "name": "John",
    "age": 25,
    "city": "New York",
    "profession": "Engineer"
}

# Check if a key exists
key_to_check = "age"
exists = key_exists(my_dict, key_to_check)

if exists:
    print(f"The key '{key_to_check}' exists in the dictionary.")
else:
    print(f"The key '{key_to_check}' does not exist in the dictionary.")
