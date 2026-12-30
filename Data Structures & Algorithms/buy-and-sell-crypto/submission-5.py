class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # do the prices come at once? or do we not know tmrws price?
        # we cant go back right? so if the price today is 8, and yesterdays is 5, we can but the stock at a price of 5 because it was yesterday
        # but if thursday was 2, am i able to see that and wait to buy on thursday?

        # if right is less than left, or, if right - left < 0, left=right, and move right 1 spot to the right
        # store to count as 0 (if less than 0)
        # if right - left > 0, store result in price hash and move right up 1. repeat until end of string
        # return max(max(output, i))
        maxPrice = 0
        L = 0

        for R in range(len(prices)):
            if prices[R] < prices[L]:
                L = R
            currPrice = prices[R] - prices[L]
            maxPrice = max(maxPrice, currPrice)
        return maxPrice
        return 0