class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count frequency of elements
        freq = {}
        topK = [[] for _ in range(len(nums) + 1)]
        res = []
        for num in nums:
            if num in freq.keys():
                freq[num] += 1
            else:
                freq[num] = 1
        
        for key, value in freq.items():
            topK[value].append(key)
            
        for i in range(len(topK) - 1, -1, -1):
            for num in topK[i]:
                res.append(num)
                if len(res) == k:
                    return res

        
 


