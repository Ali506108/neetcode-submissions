class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        freq = [[] for _ in range(len(nums)+1)]
        res = []

        for num in nums:
            counts[num]+=1
        
        for val , c in counts.items():
            freq[c].append(val)
        
        for val in range(len(freq) -1 , 0 , -1):
            for n in freq[val]:
                res.append(n)
            if len(res) == k:
                return res
        
        return res