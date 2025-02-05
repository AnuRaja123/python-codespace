def rotate_list(input_list, n):
    # Ensure n is within the range of the list length
    n = n % len(input_list)  # Handle cases where n is greater than list length
    return input_list[-n:] + input_list[:-n]

# Test the function
numbers = [12, 45, 23, 67, 34, 89]
n = 2
rotated_list = rotate_list(numbers, n)

print(f"Original list: {numbers}")
print(f"List after rotating by {n} positions: {rotated_list}")
