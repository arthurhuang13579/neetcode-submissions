class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        l = 0
        r = 1
        maxx = 0

        while r < len(prices):
            if prices[l] > prices[r]:
                l = r
                r += 1
            else:
                maxx = max(maxx, prices[r] - prices[l])
                r += 1
        return(maxx)