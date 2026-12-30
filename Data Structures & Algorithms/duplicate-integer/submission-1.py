class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # need to remember every val that get iterated into a new list/array
        # each iteration check if new val is in this array
        # if yes return true
        # if false, add seen val to new array
        # if not seen any dupes by end of array, return false

        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False