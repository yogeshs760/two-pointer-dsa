"""
Problem: Minimum Size Subarray Sum
Description: Find the minimal length of a contiguous subarray of which the sum is greater than or equal to target.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def min_sub_array_len(target: int, nums: list[int]) -> int:
    left = curr_sum = 0
    min_len = float("inf")

    for right in range(len(nums)):
        curr_sum += nums[right]
        while curr_sum >= target:
            min_len = min(min_len, right - left + 1)
            curr_sum -= nums[left]
            left += 1

    return 0 if min_len == float("inf") else int(min_len)


if __name__ == "__main__":
    print(min_sub_array_len(7, [2, 3, 1, 2, 4, 3]))  # Expected: 2
