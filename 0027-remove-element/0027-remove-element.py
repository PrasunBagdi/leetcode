class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        left, right = -1, 0
        while right<len(nums):
            if nums[right] != val:
                left += 1
                nums[left] = nums[right]
            right += 1
        return left+1