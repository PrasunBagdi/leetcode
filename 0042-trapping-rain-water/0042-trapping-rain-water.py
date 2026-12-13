class Solution:
    def trap(self, height: list[int]) -> int:
        total: int = 0
        left, right = 0, len(height)-1
        maxL, maxR = 0, 0

        while (left <= right):
            cap = 0

            if height[left] > maxL:
                maxL = height[left]
            if height[right] > maxR:
                maxR = height[right]

            if maxL > maxR:
                cap = maxR - height[right]
                right -= 1
            else:
                cap = maxL - height[left]
                left += 1
            total += cap            
            
        return total