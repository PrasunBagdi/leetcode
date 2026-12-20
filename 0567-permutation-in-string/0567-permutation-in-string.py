class Solution:
    def frequency(self, s: str) -> dict[str,int]:
        result = {}
        for i in s:
            if i in result:
                result[i] += 1
            else:
                result[i] = 0
        return result
    
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)
        freq = self.frequency(s1)
        for i in range(window, len(s2)+1):
            current = self.frequency(s2[i-window:i])
            if current == freq:
                return True
        return False