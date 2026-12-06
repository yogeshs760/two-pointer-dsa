"""
Problem: Permutation in String
Description: Return True if s2 contains a permutation of s1, or False otherwise.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def check_inclusion(s1: str, s2: str) -> bool:
    if len(s1) > len(s2):
        return False
    s1_count = [0] * 26
    s2_count = [0] * 26

    for i in range(len(s1)):
        s1_count[ord(s1[i]) - ord("a")] += 1
        s2_count[ord(s2[i]) - ord("a")] += 1

    if s1_count == s2_count:
        return True

    for i in range(len(s1), len(s2)):
        s2_count[ord(s2[i]) - ord("a")] += 1
        s2_count[ord(s2[i - len(s1)]) - ord("a")] -= 1
        if s1_count == s2_count:
            return True
    return False


if __name__ == "__main__":
    print(check_inclusion("ab", "eidbaooo"))  # Expected: True
