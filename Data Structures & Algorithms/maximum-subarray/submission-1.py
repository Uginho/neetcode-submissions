class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        ''' - looking for a subarray w the greatest sum (contigious) aka SLIDING WINDOW
            - 2 pointers that create the window. window grows in size depending on val of previoius. if + keep, if -, start new
            - need to make sure we dont go less than 0 ever
            we need to make sure an int is returned. there is a list called nums full of ints, so for loop, iteration
            - be sure to declare pointers, where they start, a variable that saves max sum subarray, and a current sum
            - if there is only one number in the list, and its negative, return the val

        '''
        maxSum = nums[0]
        currentSum = 0
        maxL, maxR = 0, 0
        L = 0


        for R in range(len(nums)):
            if currentSum < 0:
                currentSum = 0
                L = R

            currentSum += nums[R]
            if currentSum > maxSum:
                maxSum = currentSum
                maxL, maxR = L, R
                
        finalSum = max(maxSum, currentSum)

        
        return finalSum