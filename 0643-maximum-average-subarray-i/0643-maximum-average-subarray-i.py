class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        current = sum(nums[0:k])
        best = current / k
        for i in range(k,len(nums)):
            current += nums[i] - nums[i-k]
            best = max(best, current/k)
        return best