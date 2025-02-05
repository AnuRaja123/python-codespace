def find_frequency(input_list):
    # Create an empty dictionary to store frequencies
    frequency_dict = {}

    # Loop through the list and update the frequency in the dictionary
    for element in input_list:
        if element in frequency_dict:
            frequency_dict[element] += 1  # Increment the count
        else:
            frequency_dict[element] = 1  # Initialize the count for new element

    return frequency_dict

# Test the function
my_list = [12, 45, 23, 45, 67, 23, 45, 12, 89]

# Find the frequency of elements in the list
frequency = find_frequency(my_list)

print("Frequency of elements in the list:")
for key, value in frequency.items():
    print(f"Element: {key}, Frequency: {value}")
