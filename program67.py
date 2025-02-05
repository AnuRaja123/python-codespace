def iterate_dict(input_dict):
    # Iterate through dictionary using a for loop
    for key, value in input_dict.items():
        print(f"Key: {key}, Value: {value}")

# Test the function
my_dict = {
    "name": "John",
    "age": 25,
    "city": "New York",
    "profession": "Engineer"
}

# Call the function to iterate and print dictionary items
print("Iterating through the dictionary:")
iterate_dict(my_dict)
