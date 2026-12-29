class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minimum_price = prices[0]
        max_profit = 0
        for i in range(len(prices)):
            if prices[i] < minimum_price:
                minimum_price = prices[i]
            max_profit = max(max_profit,prices[i] - minimum_price)
        return max_profit