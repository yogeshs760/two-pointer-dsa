"""
Problem: Reverse String
Description: Reverse a list of characters in-place with O(1) extra memory.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def reverse_string(s: list[str]) -> None:
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1


if __name__ == "__main__":
    chars = ["h", "e", "l", "l", "o"]
    reverse_string(chars)
    print(chars)  # Expected: ['o', 'l', 'l', 'e', 'h']
