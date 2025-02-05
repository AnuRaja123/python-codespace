import keyword

def is_valid_identifier(identifier):
    if identifier.isidentifier() and not keyword.iskeyword(identifier):
        return True
    return False
test_strings = ["valid_identifier", "123invalid", "for", "valid_123", "def"]

for test in test_strings:
    if is_valid_identifier(test):
        print(f"'{test}' is a valid Python identifier.")
    else:
        print(f"'{test}' is NOT a valid Python identifier.")