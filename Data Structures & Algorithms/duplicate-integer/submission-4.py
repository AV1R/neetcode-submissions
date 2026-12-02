class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) == 0:
            return False

        seen=set(nums)
        
        return len(seen)!= len(nums)