"""
Problem: Squares of a Sorted Array
Description: Return an array of the squares of each number from a non-decreasing sorted array, also sorted in non-decreasing order.
Time Complexity: O(n)
Space Complexity: O(n)
"""

def sorted_squares(nums: list[int]) -> list[int]:
    n = len(nums)
    res = [0] * n
    left, right = 0, n - 1
    for i in range(n - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            res[i] = nums[left] ** 2
            left += 1
        else:
            res[i] = nums[right] ** 2
            right -= 1
    return res


if __name__ == "__main__":
    print(sorted_squares([-4, -1, 0, 3, 10]))  # Expected: [0, 1, 9, 16, 100]
