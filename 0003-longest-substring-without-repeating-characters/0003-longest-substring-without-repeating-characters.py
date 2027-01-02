class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        best, left, right = 0, 0, 0
        
        while right < len(s):
            if s[right] not in seen:
                seen.add(s[right])    
            elif s[right] in seen:
                while s[left] != s[right]:
                    seen.remove(s[left])
                    left += 1
                left += 1
            best = max(best, (right-left+1))
            right += 1
        
        return best