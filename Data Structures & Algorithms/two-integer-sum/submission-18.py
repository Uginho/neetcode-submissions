class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # we need the sum of two indeces to match the target
        # i and j cant match
        # return first (or least) pair
        # have a hash because we need the key:pair value
        # return indeces
        # no need for two pointers, using the enumerate function that tracks key:val pairs
        # difference variable subtracts the current val from target, we do this to confirm the number we are looking for in total{}
        
        seenHash = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seenHash:
                return [seenHash[diff], i]
            seenHash[n] = i
        return []            