class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        for r in range(len(s2)):
            if (s2[r] in s1):
                l = r
                if (sorted(s2[l: r + len(s1)]) == sorted(s1)):
                    return True

        return False