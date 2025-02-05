def average_of_elements(number_list):
    # Calculate the sum of all elements
    total = sum(number_list)
    
    # Calculate the number of elements in the list
    count = len(number_list)
    
    # Avoid division by zero
    if count == 0:
        return 0  # Return 0 or an appropriate message if the list is empty
    
    # Calculate and return the average
    return total / count

# Test the function
numbers = [12, 45, 23, 67, 34, 89, 5]
average_result = average_of_elements(numbers)

print("The average of all elements is:", average_result)
