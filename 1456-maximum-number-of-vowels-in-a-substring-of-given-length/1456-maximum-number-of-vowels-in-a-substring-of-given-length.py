class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = ['a', 'e', 'i', 'o', 'u']
        current, best = 0, 0

        for i in range(k):
            if s[i] in vowels:
                current += 1
        best = current
        
        for j in range(k, len(s)):
            if s[j] in vowels:
                current += 1
            if s[j-k] in vowels:
                current -= 1
            best = max(best, current)
        return best