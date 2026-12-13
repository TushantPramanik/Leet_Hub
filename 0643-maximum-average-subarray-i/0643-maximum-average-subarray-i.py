class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        win = sum(nums[:k])
        best = win
        for i in range(k,len(nums)):
            win = win - nums[i-k] + nums[i]
            if win > best :
                best = win 
        return best/k        