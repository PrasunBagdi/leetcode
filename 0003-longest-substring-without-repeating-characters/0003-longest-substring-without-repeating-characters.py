class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)<2:
            return len(s)
        
        r = set()
        r.add(s[0])
        best, left = 0, 0

        for right in range(1, len(s)):
            while s[right] in r:
                r.discard(s[left])
                left += 1
            r.add(s[right])
            best = max(best, right-left+1)
        
        return best

