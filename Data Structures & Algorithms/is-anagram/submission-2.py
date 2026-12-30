class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # we need to COUNT the chars seen, from two different strings coming in
        # create a hash for each array that stores each char
        # compare the two at the end, if they match return true, else false
        # set up counter for each string -- 
        # at each iteration, 1 needs to be added to current count (use get() function) of each hash. else, init to 0
        countS = {}
        countT = {}
        for char in s:
            countS[char] = 1 + countS.get(char, 0)
        for char in t:
            countT[char] = 1 + countT.get(char, 0)
        if countS == countT:
            return True
        return False