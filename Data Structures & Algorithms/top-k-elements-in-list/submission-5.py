class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ct = Counter(nums)
        minheap = []
        for n, c in ct.items():
            heapq.heappush(minheap, (c,n))
            while len(minheap) > k:
                heapq.heappop(minheap)
        ans = []
        while minheap:
            ans.append(heapq.heappop(minheap)[1])
        return ans
        