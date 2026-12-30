class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # two strings come in, we return a boolean
        # an anagram is when two words contain the same letters, but in different order
        # need to create two dictionaries that counts the characters in each string
        # check if two dictionaries match, if so, return true
        # remember w the count theory, we need to .get() the count. if hasnt been seen, return 0 and start count from there
        seenS = {}
        seenT = {}
        if len(s) != len(t):
            return False
        for char in s:
            seenS[char] = 1 + seenS.get(char, 0)
        for char in t:
            seenT[char] = 1 + seenT.get(char, 0)
        return seenS == seenT