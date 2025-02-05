def second_largest(numbers):
    # Remove duplicates by converting the list to a set, then sort the set
    unique_numbers = list(set(numbers))
    unique_numbers.sort()

    # Check if there are at least two unique numbers
    if len(unique_numbers) < 2:
        return None  # Return None if there's no second largest number

    # Return the second last element (second largest number)
    return unique_numbers[-2]

# Test the function
numbers = [12, 45, 23, 67, 34, 89, 12]
second_largest_number = second_largest(numbers)

if second_largest_number is not None:
    print("The second largest number is:", second_largest_number)
else:
    print("There is no second largest number.")
