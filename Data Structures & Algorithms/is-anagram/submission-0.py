class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # basically store the letters and count in a dictionary. [letter: count]

        # if (len(set(s)) != len(set(t))):
        #     return False;

        # letterBankS = {}

        # for letter in s:
        #     if (s in letterBankS):
        #         letterBankS[s] += 1
        #     else:
        #         letterBankS[s] = 1
        
        # letterBankT = {}

        # for letter in t:
        #     if (t in letterBankT):
        #         letterBankT[t] += 1
        #     else:
        #         letterBankT[t] = 1

        # return letterBankS == letterBankT
        return (sorted(s) == sorted(t))