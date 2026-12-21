class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seem = set()

        for num in nums:
            if num in seem:
                return True
            seem.add(num)
        
        return False
