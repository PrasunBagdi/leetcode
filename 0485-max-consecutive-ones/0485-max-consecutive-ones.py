class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_ones = 0
        current_ones = 0
        for i in nums:
            if i == 0:
                current_ones = 0
            else:
                current_ones += 1
                if current_ones > max_ones:
                    max_ones = current_ones
        return max_ones