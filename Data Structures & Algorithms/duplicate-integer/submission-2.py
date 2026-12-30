class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # need to remember every val that gets iterated, store val in a new set()
        # at each iteration checks if val has been seen and stored
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False