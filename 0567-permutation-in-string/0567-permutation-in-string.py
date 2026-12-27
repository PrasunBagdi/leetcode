class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        perm = {}
        for i in s1:
            perm[i] = perm.get(i,0)+1
        
        current = {}
        for j in s2[:len(s1)]:
            current[j] = current.get(j,0)+1
        if current == perm:
            return True
        
        left = 0
        for k in s2[len(s1):]:
            current[k] = current.get(k,0)+1
            current[s2[left]] -= 1
            if current[s2[left]] == 0:
                del current[s2[left]]
            left += 1
            if current == perm:
                return True
        return False