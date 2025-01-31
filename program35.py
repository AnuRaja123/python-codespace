def char_frequency(s):
    freq = {}  # Dictionary to store character frequencies
    
    # Loop through each character in the string
    for char in s:
        if char in freq:
            freq[char] += 1  # Increment the frequency if the character is already in the dictionary
        else:
            freq[char] = 1  # Add the character with a frequency of 1 if it's not in the dictionary
    
    return freq

# Input from the user
input_string = input("Enter a string: ")

# Get the frequency of each character
frequency = char_frequency(input_string)

# Output the frequency of each character
print("Character frequencies:")
for char, count in frequency.items():
    print(f"'{char}': {count}")
