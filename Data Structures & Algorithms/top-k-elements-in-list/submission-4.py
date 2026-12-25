class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        res = []
        freq = [[] for _ in range(len(nums)+1)]

        for num in nums:
            counts[num] = 1 + counts.get(num , 0)
        
        for val , cnt in counts.items():
            freq[cnt].append(val)
        
        for i in range(len(freq) -1,0,-1):
            for val in freq[i]:
                res.append(val)

                if len(res) == k:
                    return res