class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if (t == ""): return ""

        window, tCount = {}, {}
        have, need = 0, 0

        for letter in t:
            tCount[letter] = tCount.get(letter, 0) + 1

        need = len(tCount)
        res = [-1, -1]
        resLen = float("infinity")
        
        l = 0
        for r in range(len(s)):
            letter = s[r]
            window[letter] = window.get(letter, 0) + 1
            
            if (letter in tCount and window[letter] == tCount[letter]):
                have += 1
            
            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1
                
                window[s[l]] -= 1           # removes left from window
                if (s[l] in tCount) and (window[s[l]] < tCount[s[l]]): # when removing causes issue 
                    have -= 1
                l += 1
        l, r = res

        return s[l : r + 1]
