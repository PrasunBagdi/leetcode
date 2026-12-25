class Solution:
    def trap(self, height: list[int]) -> int:
        capacity, maxLeft, maxRight, left, right = 0, 0, 0, 0, len(height)-1
        while left<=right:
            maxLeft = max(maxLeft, height[left])
            maxRight = max(maxRight, height[right])
            if maxLeft <= maxRight:
                capacity += maxLeft-height[left]
                left += 1
            else:
                capacity += maxRight-height[right]
                right -= 1
        return capacity