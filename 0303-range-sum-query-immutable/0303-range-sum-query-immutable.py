class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums
        self.prefix_sum = [0] * len(nums)

        # building prefix sum array
        self.prefix_sum[0] = nums[0]
        for i in range(len(nums)):
            self.prefix_sum[i] = self.prefix_sum[i-1] + self.nums[i]

    def sumRange(self, left: int, right: int) -> int:
        result = self.prefix_sum[right] - self.prefix_sum[left] + self.nums[left]
        return result


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)