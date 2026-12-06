"""
Problem: Longest Substring Without Repeating Characters
Description: Find the length of the longest substring without repeating characters.
Time Complexity: O(n)
Space Complexity: O(min(n, charset))
"""

def length_of_longest_substring(s: str) -> int:
    char_index: dict[str, int] = {}
    left = max_len = 0
    for right, char in enumerate(s):
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1
        char_index[char] = right
        max_len = max(max_len, right - left + 1)
    return max_len


if __name__ == "__main__":
    print(length_of_longest_substring("abcabcbb"))  # Expected: 3
