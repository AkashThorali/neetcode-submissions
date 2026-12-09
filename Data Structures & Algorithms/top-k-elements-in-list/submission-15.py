class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count frequency of elements
        freq = {}
        for num in nums:
            if num in freq.keys():
                freq[num] += 1
            else:
                freq[num] = 1
        
        heap = []
        for key, value in freq.items():
            heapq.heappush(heap, (value, key))
            if len(heap) > k: 
                heapq.heappop(heap)

        res = []
        for i in range(len(heap)):
            res.append(heapq.heappop(heap)[1])
        return res

        
 


