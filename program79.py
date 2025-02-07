# Function to count vowels in a string
def count_vowels(s):
    vowels = 'aeiouAEIOU'  # Vowel characters (both lowercase and uppercase)
    count = 0
    
    # Iterate through each character in the string
    for char in s:
        if char in vowels:
            count += 1
            
    return count

# Input from user
input_string = input("Enter a string: ")

# Count vowels in the string
vowel_count = count_vowels(input_string)

# Display the result
print(f"The number of vowels in the string is: {vowel_count}")
