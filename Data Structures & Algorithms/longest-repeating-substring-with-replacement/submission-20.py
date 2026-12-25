class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}  # counts occurences of each character
        l, longest, mostF = 0, 0, 0
        # window - count of most freq character = replacements needed < k
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)       # increase count of this letter          

            if (r - l + 1 - max(count.values()) > k):
                count[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
            
        return longest


