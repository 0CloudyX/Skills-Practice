def letter_case_permutation(s):
    result = [""]

    for char in s:
        if char.isalpha():
            result = [x + char.lower() for x in result] + [x + char.upper() for x in result]
        else:
            result = [x + char for x in result]

    return result


# Example Usage:
print(letter_case_permutation("a1b2"))  # ["a1b2", "A1b2", "a1B2", "A1B2"]
print(letter_case_permutation("3z4"))   # ["3z4", "3Z4"]
print(letter_case_permutation("12345")) # ["12345"]