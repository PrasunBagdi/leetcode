class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        best, current, left, right = float("inf"), 0, 0, 0

        while right < len(nums):
            current += nums[right]
            while current >= target:
                best = min(best, (right-left+1))
                current -= nums[left]
                left += 1
            right += 1
        
        return (0 if best==float("inf") else best)