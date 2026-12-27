class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        sumL, sumR = sum(cardPoints[:k]), 0
        best, current = sumL+sumR, 0
        n = len(cardPoints)
        for i in range(-1, -k-1, -1):
            sumR += cardPoints[i]
            sumL -= cardPoints[k+i]
            best = max(best, sumL+sumR)
        return best    