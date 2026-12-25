class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        lastMin = prices[0];
        maxProfit = 0;

        for p in prices:
            maxProfit = max(maxProfit, p - lastMin)
            lastMin = min(lastMin, p)
        return maxProfit