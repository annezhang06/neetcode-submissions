class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # If I'm selling today, which day should I have bought?
        min_buy_price = prices[0]
        max_profit = 0
        for price in prices:
            if price < min_buy_price:
                min_buy_price = price
            if price - min_buy_price > max_profit:
                max_profit = price - min_buy_price
        return max_profit

