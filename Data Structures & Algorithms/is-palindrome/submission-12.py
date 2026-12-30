class Solution:
    def isPalindrome(self, s: str) -> bool:
        # taking in a string, return a boolean
        # trying to check if string is palindrome (eads the same when you reverse characters)
        # ignores case sensitive and non-alphanumerics (spaces, commas, etc)
        # to makes sure left and right pointers dont cross, use a while loop

        # This way was programmed w built in functions. may not be most efficient, especially w space complexity (RAM/memory) when building the new string and reverse the string
        ''' 
        newString = ""
        for char in s:
            if char.isalnum():
                newString += char.lower()
        return newString == newString[:: -1]
        return False
        '''

        
        # More space efficient, manual program
        left, right = 0, len(s) - 1
        
        while left < right: # makes sure left and right pointers dont cross
            while left < right and not self.alphaNum(s[left]): # if we want to call another function inside of an object, checks if vals are non-alphanumeric
                left += 1
            while left < right and not self.alphaNum(s[right]): # if we want to call another function inside of an object, checks if vals are non-alphanumeric
                right -= 1

            # makes sure they are lowercase, dont know why we need to though
            if s[left].lower() != s[right].lower(): 
                return False

            # updates pointer positions
            left = left + 1  
            right = right - 1

        return True
        
    def alphaNum(self, char): # helper funtion that converts chars to the correct ascii vals, enabeling us to program through non-alphanumerica
        return (ord('A') <= ord(char) <= ord('Z') or ord('a') <= ord(char) <= ord('z') or ord('0') <= ord(char) <= ord('9'))
       
            