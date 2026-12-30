class NumArray:

    def __init__(self, nums: List[int]):
        self.preFix = [] # empty array
        total = 0 # total val of current prefix sum
        for n in nums:
            total += n # add iterating n val to toal (add n to total count)
            self.preFix.append(total) # take current total and add to new prefix array
    # This is how we set up or prefix array
        

    def sumRange(self, left: int, right: int) -> int:
        preRight = self.preFix[right]
        preLeft = self.preFix[left - 1] if left > 0 else 0 # this moves the left pointer back a spot and makes it 0 no matter what
        return(preRight - preLeft)
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)

# My notes:
# calculate the sum of a window in nums that left<=right, inclusive
# okay. so NumArray is the actual array, and its asking us to return the sum of the sub arrays, based off indeces.