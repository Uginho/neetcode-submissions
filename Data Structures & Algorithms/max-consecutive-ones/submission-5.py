class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # create variables that counts what we need to track
        max_count = 0
        current_count = 0

        for i in range(len(nums)):
            if nums[i] == 1: # check if the current number is a 1
                current_count += 1 # if so, add 1 to current count
                max_count = max(max_count, current_count) # compare the max count to current. take the greater

            else:
                current_count = 0 # restart the count

        return max_count