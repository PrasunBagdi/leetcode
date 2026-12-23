class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        r = set()
        best, left = 0, 0

        if len(s)<2:
            return len(s)
        
        r.add(s[0])

        for right in range(1, len(s)):
            while s[right] in r:
                r.discard(s[left])
                left += 1
            r.add(s[right])
            best = max(best, right-left+1)
        
        return best

