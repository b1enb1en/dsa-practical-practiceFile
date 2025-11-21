# Given a signed integer x, return x with its digits reversed.


# Example 1:

# Input: x = 123
# Output: 321

# Example 2:

# Input: x = -123
# Output: -321


def reverse_integer(x):
    # convert to string and reverse
    s = str(x)[::-1]

    # if ends with '-' (because of reverse), move it to the front
    if s.endswith("-"):
        s = "-" + s[:-1]

    return int(s)

print(reverse_integer(-123))


