class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        seen = {}
        best, left, right = 0, 0, 0

        while right < len(fruits):
            fr = fruits[right]
            if fr in seen:
                seen[fr] += 1
            elif fr not in seen:
                if len(seen) >= 2:
                    while len(seen) >= 2:
                        fl = fruits[left]
                        seen[fl] -= 1
                        if seen[fl] == 0:
                            del seen[fl]
                        left += 1
                seen[fr] = 1
            right += 1
            best = max(best, sum(seen.values()))
        
        return best