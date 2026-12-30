class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            seen[n] = i
                











''' using two pointers, im looking to take the val from the left pointer and add it w the val of the right pointer. if the match == the target number, return the two indecies.

handle base case: if there is no nums, return 0.
initialize pointers: left = 0, right = 1 or len - 1
if nums[left] + nums[right] == target, return *indeces*

if nums[left] = nums[right] != target, move right one place to the right, and check again.


a hash map
if nums[i] + nums[j] == target;
    return nums[i] and nums[j]
if else:
    nums[i] = nums[j] > than target:
        append.nums[j] to hash
        nums[j] --1


seen = {}
for num in nums:
    if nums[i] != target:
        add to seen

    if 

'''