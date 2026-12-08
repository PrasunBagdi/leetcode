class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        result = ""
        for i in range(1, len(nums)):
            if nums[i-1] < nums[i]:
                if (result == "") or (result == "i"):
                    result = "i"
                else:
                    return False
            elif nums[i-1] > nums[i]:
                if (result == "") or (result == "d"):
                    result = "d"
                else:
                    return False
        return True
