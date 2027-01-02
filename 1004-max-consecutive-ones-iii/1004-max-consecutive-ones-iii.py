class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        best, left, right, count = 0, 0, 0, 0

        while right < len(nums):
            if nums[right] == 0:
                if count < k:
                    count += 1
                else:
                    while count >= k:
                        if nums[left] == 0:
                            count -= 1
                        left += 1
                    count += 1
            best = max(best, (right-left+1))
            right += 1
        
        return best