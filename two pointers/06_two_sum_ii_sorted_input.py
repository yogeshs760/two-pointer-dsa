"""
Problem: Two Sum II - Input Array Is Sorted
Description: Find two numbers in a 1-indexed sorted array that add up to a specific target number.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def two_sum(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1
    while left < right:
        curr_sum = numbers[left] + numbers[right]
        if curr_sum == target:
            return [left + 1, right + 1]
        elif curr_sum < target:
            left += 1
        else:
            right -= 1
    return []


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))  # Expected: [1, 2]
