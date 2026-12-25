class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if (len(s) == 0):
            return 0
        elif (len(s) == 1):
            return 1

        longest = 0
        
        start = 0
        end = 1

        unique = set()
        unique.add(s[0])

        while (start < end < len(s)):
            while (s[end] in unique):
                unique.remove(s[start])
                start += 1

            unique.add(s[end])
            end += 1
            longest = max(longest, len(unique))

        return longest