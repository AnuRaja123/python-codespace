def find_smallest_number(number_list):
    # Initialize the smallest number with the first element in the list
    smallest = number_list[0]
    
    # Loop through the list and compare each number
    for num in number_list:
        if num < smallest:
            smallest = num
    
    return smallest

# Test the function
numbers = [12, 45, 23, 67, 34, 89, 5]
smallest_number = find_smallest_number(numbers)

print("The smallest number is:", smallest_number)
