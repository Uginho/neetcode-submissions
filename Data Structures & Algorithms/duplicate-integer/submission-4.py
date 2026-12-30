class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # we will take in a string of ints, and return a boolean
        # we need to save every int we come across in the array
        # since we dont need key:val pairs only keep track of value, no dictionary, just a set()
        # if we come across a dupe, return True (break, only need 1 case)
        # if no in seen, .add(num) to seen set()
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False