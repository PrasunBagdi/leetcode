class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        best, count = 0, 0
        for i in nums:
            if i == 0:
                count = 0
            else:
                count += 1
                best = max(best, count)
        return best