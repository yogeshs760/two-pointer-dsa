"""
Problem: Longest Repeating Character Replacement
Description: Find the length of the longest substring containing the same letter after replacing at most k characters.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def character_replacement(s: str, k: int) -> int:
    count: dict[str, int] = {}
    left = max_freq = max_len = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        max_freq = max(max_freq, count[s[right]])

        while (right - left + 1) - max_freq > k:
            count[s[left]] -= 1
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len


if __name__ == "__main__":
    print(character_replacement("AABABBA", 1))  # Expected: 4
