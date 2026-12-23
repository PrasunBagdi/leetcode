class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return 0

        count, left, best = 0, 0, 0

        for right in range(0, len(nums)):
            if nums[right] == 0:
                if count == 0:
                    count += 1
                else:
                    while nums[left] != 0:
                        left += 1
                    left += 1
            best = max(best, right-left+1)
        
        return best-1