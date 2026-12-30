class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        ''' - we will be taking in a list of ints and one int. and returning a boolean
            - we will iterate through a list and keep track of everything we see into a hashmap
            - if we come across an int that is already in the hashmap (duplicate), we check the distance apart of each other
            - if it is no further apart than k, return true
            - if no, update current index 
            - else, return false
        '''
        
        # HashMap -- key:value pairs. -- key=int. val=index -- enumerate

        seen = {}

        for i, num in enumerate(nums):
            if num in seen and i - seen[num] <= k:
                return True
            seen[num] = i
        return False