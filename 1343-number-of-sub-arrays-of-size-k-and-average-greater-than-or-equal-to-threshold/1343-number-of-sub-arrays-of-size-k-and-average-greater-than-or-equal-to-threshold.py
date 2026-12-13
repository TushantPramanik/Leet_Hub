class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        count = 0
        win = sum(arr[:k])
        for i in range(k, len(arr) + 1):
            if (win / k) >= threshold:
                count += 1
            if i < len(arr):
                win = win - arr[i-k] + arr[i]
        return count