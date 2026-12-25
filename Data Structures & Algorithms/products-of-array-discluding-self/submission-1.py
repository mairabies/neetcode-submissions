class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        out = []
        #prefix
        for n in range(1, len(nums)):
            prefix[n] = prefix[n - 1] * nums[n - 1]
        print(prefix)

        #suffix
        for n in range(len(nums) - 2, -1, -1):
            suffix[n] = suffix[n + 1] * nums[n + 1]
        print(suffix)

        for i in range(len(nums)):
            out.append(prefix[i] * suffix[i])
        return out
    
