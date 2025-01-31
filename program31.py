def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# Function to print prime numbers in a range
def print_primes_in_range(start, end):
    for num in range(start, end + 1):
        if is_prime(num):
            print(num, end=" ")

# Input from the user
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# Print prime numbers in the given range
print(f"Prime numbers between {start} and {end} are:")
print_primes_in_range(start, end)
