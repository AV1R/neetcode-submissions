class Solution:
    def maxArea(self, heights: List[int]) -> int:
        currMaxSum=0
        left=0
        right=len(heights) - 1
        maxAmountWater=0
        while left < right:
            minPosibleArea = min(heights[left],heights[right])
            base=right-left
            currMaxSum= minPosibleArea * base
            if currMaxSum > maxAmountWater:
                maxAmountWater=currMaxSum
            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1
            
        return maxAmountWater
        