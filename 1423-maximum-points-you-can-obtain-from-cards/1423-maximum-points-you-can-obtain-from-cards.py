class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        window = len(cardPoints)-k
        current = sum(cardPoints[:window])
        best = current
        total = sum(cardPoints)

        for i in range(window, len(cardPoints)):
            current += cardPoints[i] - cardPoints[i-window]
            best = min(best, current)
        
        return total-best