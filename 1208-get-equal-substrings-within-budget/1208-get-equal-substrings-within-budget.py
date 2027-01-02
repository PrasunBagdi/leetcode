class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        best, current, left, right = 0, 0, 0, 0

        while right < len(s):
            current += abs(ord(s[right]) - ord(t[right]))
            while current > maxCost:
                current -= abs(ord(s[left]) - ord(t[left]))
                left += 1
            best = max(best, (right-left+1))
            right += 1
        
        return best