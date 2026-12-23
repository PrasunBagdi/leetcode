class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        best, count, left = 0, 0, 0

        for right in range(0, len(nums)):
            if nums[right] == 0:
                if count < k:
                    count += 1
                else:
                    while nums[left] != 0:
                        left += 1
                    left += 1
            best = max(best, right-left+1)
        
        return best