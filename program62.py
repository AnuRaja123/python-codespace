def merge_dictionaries(dict1, dict2):
    # Merge two dictionaries using the update() method
    merged_dict = dict1.copy()  # Create a copy of the first dictionary
    merged_dict.update(dict2)   # Update the copy with the second dictionary
    return merged_dict

# Test the function
dict1 = {"name": "John", "age": 25}
dict2 = {"city": "New York", "profession": "Engineer"}

# Merge the dictionaries
merged_dict = merge_dictionaries(dict1, dict2)

print("Merged Dictionary:", merged_dict)
