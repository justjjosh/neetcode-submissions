class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #have a two pointers(sliding window) that calculates max profit
        l, r = 0, 1
        max_profit = 0
        #a while loop(as long as)
        while r < len(prices):
            buy = prices[l]
            sell = prices[r]
            if sell > buy:
                profit = sell - buy
                max_profit = max(max_profit, profit)
            else:
                l = r
            r += 1
        return max_profit

