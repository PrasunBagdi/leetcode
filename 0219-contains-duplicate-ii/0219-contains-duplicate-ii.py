class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        d = {}
        for i,v in enumerate(nums):
            if (v in d) and (abs(d[v]-i) <= k):
                return True
            else:
                d[v] = i
        return False