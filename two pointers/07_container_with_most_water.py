"""
Problem: Container With Most Water
Description: Find two vertical lines that together with the x-axis form a container holding the maximum amount of water.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def max_area(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    max_water = 0
    while left < right:
        width = right - left
        max_water = max(max_water, min(height[left], height[right]) * width)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return max_water


if __name__ == "__main__":
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # Expected: 49
