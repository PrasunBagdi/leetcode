class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        seen = {}
        best, left = 0, 0

        for right in range(0, len(fruits)):
            fl, fr = fruits[left], fruits[right]
            if fr not in seen:
                if len(seen) == 2:
                    while len(seen) > 1:
                        seen[fl] -= 1
                        if seen[fl] == 0:
                            del seen[fl]
                        left += 1
                        fl = fruits[left]
                    seen[fr] = 1
                elif len(seen) < 2:
                    seen[fr] = 1
            elif fr in seen:
                seen[fr] += 1
            best = max(best, right-left+1)
        
        return best