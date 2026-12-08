class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        first, second = float("-inf"), float("-inf")
        high_index = None

        for i in range(len(nums)):
            if nums[i] > first:
                second = first
                first = nums[i]
                high_index = i
            elif nums[i] > second:
                second = nums[i]

        if second*2 <= first:
            return high_index
        else:
            return -1