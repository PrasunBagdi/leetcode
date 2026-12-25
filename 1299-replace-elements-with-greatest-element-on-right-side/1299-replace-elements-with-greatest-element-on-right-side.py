class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        best, n = -1, len(arr)
        for i in range(-1, -n-1, -1):
            temp = arr[i]
            arr[i] = best
            best = max(best,temp)
        return arr