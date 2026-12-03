class Solution(object):
    def maxProfit(self, prices):
        store = 0
        for i in range(len(prices) - 1):
            if prices[i+1] - prices[i] > 0:
                store += prices[i+1] - prices[i]
            else:
                continue
        return store
        
        