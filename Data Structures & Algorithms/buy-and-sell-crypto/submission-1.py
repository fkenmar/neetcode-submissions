class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        l,r = 0,1
        p = 0

        while r < n:
            if prices[l] < prices[r]:
                prof = prices[r] - prices[l]
                p = max(p,prof)
            else:
                l = r
            r += 1
        return p

        