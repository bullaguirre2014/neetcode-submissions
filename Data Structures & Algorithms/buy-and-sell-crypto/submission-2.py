class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minbuy = prices[0]

        for sellprice in prices:
            maxprofit = max(maxprofit, sellprice - minbuy)
            minbuy = min(minbuy,sellprice)
        return maxprofit