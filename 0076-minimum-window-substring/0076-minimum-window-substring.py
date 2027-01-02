class Solution:
    def minWindow(self, s: str, t: str) -> str:
        best, result, formed, left, right = float("inf"), "", 0, 0, 0
        freq, current = {}, {}
        for i in t:
            freq[i] = freq.get(i,0)+1

        while right < len(s):
            current[s[right]] = current.get(s[right], 0) + 1
            if (s[right] in freq) and (current[s[right]] == freq[s[right]]):
                formed += 1
            while formed == len(freq):
                if (right-left+1) < best:
                    best = right-left+1
                    result = s[left:right+1]
                if (s[left] in freq) and (current[s[left]] == freq[s[left]]):
                    formed -= 1
                current[s[left]] -= 1
                left += 1
            right += 1
        
        return result