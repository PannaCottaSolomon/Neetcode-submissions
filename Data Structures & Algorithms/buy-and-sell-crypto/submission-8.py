class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 2:
            return 0

        ans = 0
        left = 0

        while left < len(prices) - 1:
            buyPrice = prices[left]
            right = left + 1
            sellPrice = prices[right]

            while buyPrice < sellPrice and right < len(prices):
                sellPrice = prices[right]
                profit = sellPrice - buyPrice
                # print(profit, buyPrice, sellPrice)
                ans = max(ans, profit)
                right += 1

            # print("break")
            left = right

        ans = max(ans, prices[-1] - prices[-2])


        return ans