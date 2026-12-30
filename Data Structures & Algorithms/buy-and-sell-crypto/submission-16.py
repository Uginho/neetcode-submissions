class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # will take in a list of ints and return an int
        # we get the weeks prices all at once
        # we can buy forward but not backwards
        # sliding window -- need to take two pointers and check the diff
        # we widen the window (iterate right pointer) if our left pointer is good position to buy (stay)
        # left pointer is buy price, right poiner is sell price
        # create a hash that stores key:val pairs
        # need to compare current price w the max price we've seen/calculated
        # range(len()) to iterate?
        maxPrice = 0
        left = 0
        for right in range(len(prices)):
            if prices[right] < prices[left]:
                left = right
                right + 1
            if prices[right] > prices[left]:
                currPrice = prices[right] - prices[left]
                maxPrice = max(maxPrice, prices[right] - prices[left])
        return maxPrice