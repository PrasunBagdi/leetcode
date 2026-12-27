class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        best, current = 0, 0
        for i in gain:
            current += i
            best = max(best, current)
        return best