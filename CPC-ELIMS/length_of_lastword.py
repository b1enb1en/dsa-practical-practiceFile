# Given a string s consisting of words and spaces, return the length of the last word in the string.

# A word is a maximal substring consisting of non-space characters only.

# Example 1:

# Input: s = "Hello World"
# Output: 5
# Explanation: The last word is "World" with length 5.
# Example 2:

# Input: s = "   fly me   to   the moon  "
# Output: 4
# Explanation: The last word is "moon" with length 4.
# Example 3:

# Input: s = "luffy is still joyboy"
# Output: 6


def length_of_last_word(s: str) -> int:
    words = s.strip().split()  # remove leading/trailing spaces and split
    return len(words[-1]) if words else 0

print(length_of_last_word("It's you're fault!"))
