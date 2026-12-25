class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for val in strs:
            count = [0]*26

            for i in val:
                count[ord(i) - ord('a')] +=1
            
            res[tuple(count)].append(val)
        
        return list(res.values())