class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        result = []
        n = len(p)
        
        freq = {}
        for i in p:
            freq[i] = freq.get(i,0)+1
        
        current = {}
        for j in s[:n]:
            current[j] = current.get(j,0)+1
        
        if current == freq:
            result.append(0)
        
        for k in range(n, len(s)):
            current[s[k]] = current.get(s[k],0)+1
            current[s[k-n]] -= 1
            if current[s[k-n]] == 0:
                del current[s[k-n]]
            if current == freq:
                result.append(k-n+1)
        
        return result