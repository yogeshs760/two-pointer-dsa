"""
Problem: Sort Colors
Description: Sort an array containing 0s, 1s, and 2s in-place in a single pass using the Dutch National Flag algorithm.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def sort_colors(nums: list[int]) -> None:
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1


if __name__ == "__main__":
    colors = [2, 0, 2, 1, 1, 0]
    sort_colors(colors)
    print(colors)  # Expected: [0, 0, 1, 1, 2, 2]
