class Solution:
    def maxArea(self, height: list[int]) -> int:
        best, left, right = 0, 0, len(height)-1
        while left<right:
            current = min(height[left], height[right]) * (right-left)
            best = max(best, current)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best