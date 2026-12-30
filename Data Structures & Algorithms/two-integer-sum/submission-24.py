class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # two integers come in, one list of ints come out (indeces)
        # a target number gets passed in as a parameter, no need to initialize
        # key:val pairs: key=num. val=index.
        # can use enumerate to track both key;val pairs
        # will create a seen_hash dictionary to track and store key val pairs (we need the number as key to grab val as index)
        # create a diff variable that subtracts current val from target, to confirm the number we are looking for in seen hash
        # return the val in the key[diff] and the current index [i]
        # brute force would check each val, store it and remember the index, then move to the next val and check if it adds up to target
        seen_hash = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen_hash:
                return [seen_hash[diff], i]
            seen_hash[n] = i
        return []