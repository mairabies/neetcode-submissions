class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0
        
        l = 0
        r = len(height) - 1

        preMax = height[l]
        sufMax = height[r]

        while (l < r):
            if preMax < sufMax:
                l += 1
                preMax = max(preMax, height[l])     # keeps track of the last highest wall on the left
                water += preMax - height[l]
            else:
                r -= 1
                sufMax = max(sufMax, height[r])      # last highest on the right
                water += sufMax - height[r]
        
        return water


        
        