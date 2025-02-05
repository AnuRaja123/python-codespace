def find_key_with_max_value(input_dict):
    # Use the max() function with a custom key argument to find the key with the max value
    max_key = max(input_dict, key=input_dict.get)
    return max_key, input_dict[max_key]

# Test the function
my_dict = {
    "a": 12,
    "b": 45,
    "c": 23,
    "d": 67,
    "e": 34
}

# Find the key with the maximum value
key, value = find_key_with_max_value(my_dict)

print(f"The key with the maximum value is: '{key}' with a value of {value}.")
