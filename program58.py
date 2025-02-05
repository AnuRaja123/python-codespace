def unpack_tuple(input_tuple):
    # Unpack the tuple into variables
    a, b, c, d = input_tuple
    return a, b, c, d

# Test the function with a tuple
my_tuple = (12, 45, 23, 67)

# Unpack the tuple into variables
a, b, c, d = unpack_tuple(my_tuple)

print("Unpacked variables:")
print("a =", a)
print("b =", b)
print("c =", c)
print("d =", d)
