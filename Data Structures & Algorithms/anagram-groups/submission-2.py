class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)                  #creates dictionary with default value of empty list. So key -> values: [1, 2, 3, etc.]

        for word in strs:
            sortedWord = ''.join(sorted(word))      #sorts string
            groups[sortedWord].append(word)         # adds sorted word (key) and actual word (value)
        return list(groups.values())                # returns values of groups in array

        # Best solution, I did not do ---------------------------------------------------------------------------

        # groups = defaultdict(list)

        # for word in strs:
        #     letterCount = [0] * 26                  # defaults to [0, 0, 0...] w/ 26 length

        #     for c in word:
        #         letterCount[ord(c) - ord('a')] += 1 # ord() returns unicode of character - a to get the index. 
        #     groups[tuple(letterCount)].append(word)  # we do tuple bcs it makes it immutable which it HAS to be to be used as a key
        #                                              # remember tuples can be any length, not just 2
        # return list(groups.values())