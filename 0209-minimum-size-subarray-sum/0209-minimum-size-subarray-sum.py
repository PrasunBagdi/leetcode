class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        best, current, left = float('inf'), 0, 0
        for right in range(0, len(nums)):
            current += nums[right]
            while current >= target:
                best = min(best, right-left+1)
                current -= nums[left]
                left += 1
        
        if best == float("inf"):
            return 0
        else:
            return best