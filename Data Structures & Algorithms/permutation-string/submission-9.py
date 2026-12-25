class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if (len(s1) > len(s2)):
            return False
        
        s1Count = [0] * 26
        s2Count = [0] * 26

        # intilize s1 array
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1    # gets correct index for letter 
            s2Count[ord(s2[i]) - ord('a')] += 1    # intilizes first n letters
        
        matches = 0

        for i in range(26):                     # go through all alphabet
            if s1Count[i] == s2Count[i]:
                matches += 1 
            else: 0        

        l = 0
        for r in range(len(s1), len(s2)):       # starts us at right of first window.
            if (matches == 26):
                return True
            
            # right slider
            i = ord(s2[r]) - ord('a')                #index of count arrays
            s2Count[i] += 1
            if s1Count[i] == s2Count[i]:
                matches += 1 
            elif s1Count[i] + 1 == s2Count[i]:  # they were equal but now unequal
                matches -= 1

            # left slider
            i = ord(s2[l]) - ord('a')                
            s2Count[i] -= 1
            if s1Count[i] == s2Count[i]:
                matches += 1 
            elif s1Count[i] - 1 == s2Count[i]:  
                matches -= 1
            
            l += 1
        return matches == 26
