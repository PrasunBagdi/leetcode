class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        left, right, best = 0, 0, 0

        while right < len(s):
            freq[s[right]] = freq.get(s[right], 0) + 1
            while (right-left+1) - max(freq.values()) > k:
                freq[s[left]] -= 1
                left += 1
            best = max(best, (right-left+1))
            right += 1
        
        return best