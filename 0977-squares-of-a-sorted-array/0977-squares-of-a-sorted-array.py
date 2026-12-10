class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        result = [0] * len(nums)
        front, end, insert = 0, len(nums)-1, len(nums)-1

        while (front<=end):
            left = abs(nums[front] ** 2)
            right = abs(nums[end] ** 2)
            
            if left>right:
                value = left
                front += 1
            else:
                value = right
                end -= 1
            
            result[insert] = value
            insert -= 1
    
        return result