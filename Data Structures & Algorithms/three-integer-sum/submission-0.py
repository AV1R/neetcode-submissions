class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        
        for i in range(len(nums) - 2):
            # regla de duplicados #1: mismo valor fijo dos veces → mismos triplets
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            l, r = i + 1, len(nums) - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                
                if total < 0:
                    l += 1              # suma muy chica → necesito algo más grande
                elif total > 0:
                    r -= 1              # suma muy grande → algo más chico
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    # regla de duplicados #2: saltar valores repetidos en los punteros
                    while l < r and nums[l] == nums[l + 1]:
                        l += 1
                    while l < r and nums[r] == nums[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
        
        return res