class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:
        result = [-1] * len(nums)
        window = 2*k+1

        if window>len(nums):
            return result
        
        current = sum(nums[:window])
        result[k] = current//window
        
        for i in range(k+1, len(nums)-k):
            current += nums[i+k] - nums[i-k-1]
            result[i] = current//window
        
        return result
            
