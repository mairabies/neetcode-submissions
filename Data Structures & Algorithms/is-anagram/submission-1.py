class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lttr_s = {}
        lttr_t = {}
        for i in s:
            lttr_s[i] = lttr_s.get(i, 0) + 1

        for i in t:
            lttr_t[i] = lttr_t.get(i, 0) + 1
        
        return lttr_s == lttr_t