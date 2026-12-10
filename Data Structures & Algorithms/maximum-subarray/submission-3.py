class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currSum = 0
        maxSum = -math.inf
        for n in nums:
            currSum = max(currSum + n, n)
            maxSum = max(maxSum, currSum)
        return maxSum




        