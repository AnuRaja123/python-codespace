# Define the function to check if a number is prime
def is_prime(number):
    if number <= 1:
        return False  # Numbers less than or equal to 1 are not prime
    for i in range(2, int(number ** 0.5) + 1):  # Check up to the square root of the number
        if number % i == 0:
            return False  # If divisible by any number, it's not prime
    return True  # If no divisors found, it's prime

# Test the function
num = 29
if is_prime(num):
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")
