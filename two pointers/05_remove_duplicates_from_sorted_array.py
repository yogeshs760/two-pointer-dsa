"""
Problem: Remove Duplicates from Sorted Array
Description: Remove duplicates in-place from a sorted array such that each unique element appears only once, returning the new length.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def remove_duplicates(nums: list[int]) -> int:
    if not nums:
        return 0
    insert_pos = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[i - 1]:
            nums[insert_pos] = nums[i]
            insert_pos += 1
    return insert_pos


if __name__ == "__main__":
    arr = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates(arr)
    print(k, arr[:k])  # Expected: 5 [0, 1, 2, 3, 4]
