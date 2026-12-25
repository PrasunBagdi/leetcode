class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        state = ""
        for i in range(1,len(nums)):
            if nums[i-1] < nums[i]:
                if state == "decrease":
                    return False
                elif state == "":
                    state = "increase"
            elif nums[i-1] > nums[i]:
                if state == "increase":
                    return False
                elif state == "":
                    state = "decrease"
        return True