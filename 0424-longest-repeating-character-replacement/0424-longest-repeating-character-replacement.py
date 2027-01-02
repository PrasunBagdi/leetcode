class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        left, right, best, maxF = 0, 0, 0, 0

        while right < len(s):
            freq[s[right]] = freq.get(s[right], 0) + 1
            maxF = max(maxF, freq[s[right]])
            window = right-left+1
            while window-maxF > k:
                freq[s[left]] -= 1
                left += 1
                window -= 1

            best = max(best, window)
            right += 1
        
        return best