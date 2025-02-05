def find_largest_number(number_list):
    # Initialize the largest number with the first element in the list
    largest = number_list[0]
    
    # Loop through the list and compare each number
    for num in number_list:
        if num > largest:
            largest = num
    
    return largest

# Test the function
numbers = [12, 45, 23, 67, 34, 89, 5]
largest_number = find_largest_number(numbers)

print("The largest number is:", largest_number)
