class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # we need to count the chars seen
        # two different strings coming in
        # create a hash for each array that stores seen chars
        # compare the two at the end, if they match return true, else false

        seenS = {}
        seenT = {}

        for char in s:
            seenS[char] = 1 + seenS.get(char, 0)
        for char in t:
            seenT[char] = 1 + seenT.get(char, 0)

        if seenS == seenT:
            return True
        return False
