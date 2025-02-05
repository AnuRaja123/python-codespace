def sum_of_elements(number_list):
    # Initialize a variable to hold the sum
    total = 0
    
    # Loop through the list and add each number to the total
    for num in number_list:
        total += num
    
    return total

# Test the function
numbers = [12, 45, 23, 67, 34, 89, 5]
sum_result = sum_of_elements(numbers)

print("The sum of all elements is:", sum_result)
