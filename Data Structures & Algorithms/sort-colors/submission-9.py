class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        counts = [0, 0, 0]
        for num in nums:
            counts[num] += 1

        i = 0
        for val in range(len(counts)):
            for n in range(counts[val]):
                nums[i] = val
                i += 1

        return