class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers)-1
        while left<right:
            value = numbers[left] + numbers[right]
            if value == target:
                return [left+1, right+1]
            elif value > target:
                right -= 1
            elif value < target:
                left += 1