class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        dict()
        countS = {}
        countT = {}

        for char in s: # iterating through each char in string
            countS[char] = 1 + countS.get(char, 0) # the current char in the count map is 1 + the chars curent count in the map.

        for char in t:
            countT[char] = 1 + countT.get(char, 0) # if the char is not in current map, return 0. making it 1 + 0 = 1, the first count in the map

        if countS == countT:
            return True

        return False