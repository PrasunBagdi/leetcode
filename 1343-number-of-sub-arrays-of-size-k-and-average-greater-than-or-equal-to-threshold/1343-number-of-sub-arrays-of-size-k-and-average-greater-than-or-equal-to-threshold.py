class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        avg = sum(arr[0:k]) / k
        count = 1 if avg>=threshold else 0
        for i in range(k,len(arr)):
            avg = avg + ( (arr[i] - arr[i-k]) / k )
            count += (1 if avg>=threshold else 0)
        return count