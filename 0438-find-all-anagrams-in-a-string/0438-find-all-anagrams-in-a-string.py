class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        result = []
        
        window = len(p)
        if len(s) < window:
            return result
        
        freq = {}
        for i in p:
            freq[i] = freq.get(i,0) + 1

        current = {}
        for i in s[:window]:
            current[i] = current.get(i,0) + 1
        
        if current == freq:
            result.append(0)
        
        for i in range(window, len(s)):
            outgoing = s[i-window]
            current[outgoing] -= 1
            if current[outgoing] == 0:
                current.pop(outgoing)

            incoming = s[i]
            current[incoming] = current.get(incoming,0) + 1
        
            if current == freq:
                result.append(i-window+1)
        
        return result