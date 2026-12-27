class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        current = 0
        for i in range(len(customers)):
            if i<minutes:
                current += customers[i]
            else:
                if not grumpy[i]:
                    current += customers[i]
        best = current
        for j in range(minutes, len(customers)):
            if grumpy[j]:
                current += customers[j]
            if grumpy[j-minutes]:
                current -= customers[j-minutes]
            best = max(best, current)
        return best