class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        # find max candies
        max_candies = float("-inf")
        for c in candies:
            if c > max_candies:
                max_candies = c
        
        # actual answer
        result = []
        for c in candies:
            if (c + extraCandies) >= max_candies:
                result.append(True)
            else:
                result.append(False)
        return result