class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        avg = sum(nums[0:k]) / k
        best = avg
        for i in range(k,len(nums)):
            avg = avg + ( (nums[i] - nums[i-k]) / k )
            best = max(best, avg)
        return best