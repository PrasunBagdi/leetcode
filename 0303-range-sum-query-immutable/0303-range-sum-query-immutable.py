class NumArray:

    def __init__(self, nums: list[int]):
        self.nums: list[int] = nums
        self.prefix: list[int] = [0]*(len(nums)+1)

        self.prefix[0], self.prefix[1] = 0, self.nums[0]
        for i in range(1, len(self.nums)):
            self.prefix[i+1] = self.prefix[i] + self.nums[i]

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right+1]-self.prefix[left]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)