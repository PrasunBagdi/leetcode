class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        left, right = 0, len(nums)-1
        result = [0] * len(nums)
        index = -1
        while left<=right:
            lvalue, rvalue = abs(nums[left])**2, abs(nums[right])**2
            if lvalue>=rvalue:
                result[index] = lvalue
                left += 1
            elif lvalue<rvalue:
                result[index] = rvalue
                right -= 1
            index -= 1
        return result
