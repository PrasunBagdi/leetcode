class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        result = [False] * len(candies)
        top = max(candies)
        for i,v in enumerate(candies):
            if v + extraCandies >= top:
                result[i] = True
        return result