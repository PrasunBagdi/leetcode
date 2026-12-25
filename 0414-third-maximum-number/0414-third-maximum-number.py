class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first, second, third = float('-inf'), float('-inf'), float('-inf')
        seen = set()
        for i in nums:
            if i not in seen:
                if i > first:
                    third = second
                    second = first
                    first = i
                elif i > second:
                    third = second
                    second = i
                elif i > third:
                    third = i
                seen.add(i)
        if third != float('-inf'):
            return third
        else:
            return first