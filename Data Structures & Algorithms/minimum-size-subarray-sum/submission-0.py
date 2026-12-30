class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L, total = 0, 0 # init L pointer and total counter
        length = len(nums) + 1 # the total length of the array + 1, making sure the + 1 breaks out

        for R in range(len(nums)):
            total += nums[R] # add nums[R] val to total val
            while total >= target: # while total is greater than or equal to target (in instructions), check
                length = min(R - L + 1, length) # re init length, take min between current window and prev.
                total -= nums[L]
                L += 1
        return length if length <= len(nums) else 0

        