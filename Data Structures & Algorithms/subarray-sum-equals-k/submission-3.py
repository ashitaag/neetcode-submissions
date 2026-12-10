class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        csum = 0
        prefixSum = {0:1}
        for n in nums:
            csum += n
            diff = csum - k
            res += prefixSum.get(diff, 0)
            prefixSum[csum] = 1+ prefixSum.get(csum, 0)
        return res




        