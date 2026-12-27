class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        # if len(nums) == 1:
        #     return [0]
        
        n = len(nums)
        leftSum, rightSum, answer = [0]*n, [0]*n, [0]*n

        for i in range(1,n):
            leftSum[i] = leftSum[i-1] + nums[i-1]
            rightSum[-i-1] = rightSum[-i] + nums[-i]
        
        for j in range(n):
            answer[j] = abs(leftSum[j] - rightSum[j])
        return answer