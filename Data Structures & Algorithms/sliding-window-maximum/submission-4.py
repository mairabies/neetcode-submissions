class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == 1 or k == 1: return nums
        res = []

        l = 0
        for r in range(k, len(nums) + 1):
            print(l, r)
            res.append(max(nums[l: r]))
            l += 1
        
        return res