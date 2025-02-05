def slice_tuple(input_tuple, start, end):
    # Slice the tuple from start to end (excluding the end index)
    return input_tuple[start:end]

# Test the function
my_tuple = (12, 45, 23, 67, 34, 89)

# Slice the tuple from index 1 to 4
sliced_tuple = slice_tuple(my_tuple, 1, 4)

print("Original tuple:", my_tuple)
print("Sliced tuple:", sliced_tuple)
