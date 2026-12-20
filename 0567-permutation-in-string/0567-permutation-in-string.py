class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)
        if len(s2) < window:
            return False
        
        freq = {}
        for i in s1:
            freq[i] = freq.get(i,0) + 1

        current = {}
        for i in s2[:window]:
            current[i] = current.get(i,0) + 1
        
        if current == freq:
            return True
        
        for i in range(window, len(s2)):
            outgoing = s2[i-window]
            current[outgoing] -= 1
            if current[outgoing] == 0:
                current.pop(outgoing)

            incoming = s2[i]
            current[incoming] = current.get(incoming,0) + 1
        
            if current == freq:
                return True
        
        return False
