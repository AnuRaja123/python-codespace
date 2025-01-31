def count_vowels_and_consonants(s):
    vowels = "aeiouAEIOU"  # Vowels (both lowercase and uppercase)
    vowel_count = 0
    consonant_count = 0

    # Loop through each character in the string
    for char in s:
        if char.isalpha():  # Check if the character is a letter
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
    
    return vowel_count, consonant_count

# Input from the user
input_string = input("Enter a string: ")

# Count vowels and consonants
vowels, consonants = count_vowels_and_consonants(input_string)

# Output the result
print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
