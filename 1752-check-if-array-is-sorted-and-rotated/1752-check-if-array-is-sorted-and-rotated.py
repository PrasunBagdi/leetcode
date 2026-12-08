class Solution:
    def check(self, nums: list[int]) -> bool:
        rotations = 0

        for i in range(len(nums)):
            if nums[i-1] > nums[i]:
                rotations += 1
        
        return (rotations < 2)