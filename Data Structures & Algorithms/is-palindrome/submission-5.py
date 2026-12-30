class Solution:
    def isPalindrome(self, s: str) -> bool:
        # taking in a string, return a boolean
        # trying to check if string is palindrome (eads the same when you reverse characters)
        # ignores case sensitive and non-alphanumerics (spaces, commas, etc)
        newString = ""
        for char in s:
            if char.isalnum():
                newString += char.lower()
        return newString == newString[:: -1]
        return False

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        '''
        left, right = 0, len(s) - 1

        for left, right in range(len) - 1:
            if left == right:
                return False
        return True '''
        