class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        front, end = 0, len(nums)-1
        while (front<end):
            summed = nums[front] + nums[end]
            if summed == target:
                return [front+1, end+1]
            elif summed > target:
                end -= 1
            elif summed < target:
                front += 1
        