class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # always use Hashes in the context of duplicates
        # O(n) time

        # h = set()                 #set creates a hash set
        # for num in nums:
        #     if num in h:
        #         return True
        #     seen.add(num)
        # return False

        # ORRR, just convert the array to a set and see if they're the same length

        return len(set(nums)) < len(nums)