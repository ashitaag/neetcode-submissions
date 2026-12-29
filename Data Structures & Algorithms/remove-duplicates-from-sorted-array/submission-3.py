class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        w = 1
        i = 1
        for i in range(1, len(nums)):
            if nums[i-1] != nums[i]:
                nums[w] = nums[i]
                w += 1
        return w
        