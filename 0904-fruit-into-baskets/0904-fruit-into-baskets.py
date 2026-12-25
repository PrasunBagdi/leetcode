class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        seen = {}
        best, left = 0, 0
        fl = fruits[left]

        for right in range(0, len(fruits)):
            fr = fruits[right]
            if fr not in seen:
                seen[fr] = 1
                if len(seen) == 3:
                    while len(seen) > 2:
                        seen[fl] -= 1
                        if seen[fl] == 0:
                            del seen[fl]
                        left += 1
                        fl = fruits[left]
            elif fr in seen:
                seen[fr] += 1
            best = max(best, right-left+1)
        
        return best