"""
Problem: Maximum Average Subarray I
Description: Find a contiguous subarray of length k that has the maximum average value and return this value.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def find_max_average(nums: list[int], k: int) -> float:
    curr_sum = sum(nums[:k])
    max_sum = curr_sum
    for i in range(k, len(nums)):
        curr_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, curr_sum)
    return max_sum / k


if __name__ == "__main__":
    print(find_max_average([1, 12, -5, -6, 50, 3], 4))  # Expected: 12.75
