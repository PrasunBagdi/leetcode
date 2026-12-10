class Solution:
    def maxArea(self, height: list[int]) -> int:
        hcap = 0
        front, end = 0, len(height)-1

        while (front<end):
            cap = (end-front) * min(height[front], height[end])
            if cap > hcap:
                hcap = cap
            
            if height[front] < height[end]:
                front += 1
            else:
                end -= 1
        
        return hcap