class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        n = len(customers)
        total = sum(customers[:minutes])
        for i in range(minutes, n):
            if not grumpy[i]:
                total += customers[i]
        best = total

        for i in range(minutes, n):
            if grumpy[i]:
                total += customers[i]
            if grumpy[i-minutes]:
                total -= customers[i-minutes]
            best = max(best, total)
        
        return best