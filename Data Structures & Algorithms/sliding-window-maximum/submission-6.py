class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        l, r = 0, 0

        q = collections.deque()  # this is how you make deque

        while (r < len(nums)):
            while (q and nums[q[-1]] < nums[r]):       # while q exists, and our current value is bigger, we pop
                q.pop()
            
            q.append(r)             # we r js gonna store indicies cause its easier

            # if window is oob of windo, we remove it
            if (l > q[0]):
                q.popleft()

            # edge case incase l, r hasnt reached k window size
            if (r + 1) >= k:
                res.append(nums[q[0]])  
                l += 1              # only update left when we've reached window size
            r += 1
        
        return res