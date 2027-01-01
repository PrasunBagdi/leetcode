class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer, leftProd, rightProd = [1]*n, [1]*n, [1]*n

        for i in range(1, n):
            leftProd[i] = leftProd[i-1] * nums[i-1]
            rightProd[-(i+1)] = rightProd[-i] * nums[-i]
        
        for j in range(n):
            answer[j] = leftProd[j] * rightProd[j]
        
        return answer