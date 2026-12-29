"""
You are given an array prices where prices[i] is the price of a given stock on the ith day.

You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.
"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l, r = 0, 0
        res = 0

        while r < len(prices):
            res = max(res, prices[r] - prices[l])
            if prices[r] < prices[l]:
                l = r
            r += 1
        return res

"""
This solution uses two pointers, where l is the day with the lowest price seen so far (the best day to buy) and r is the day being considered for selling.
For each r, the profit from buying on day l and selling on day r is compared to the best profit found so far.
If the price on day r is lower than the price on day l, l moves to r, since buying at the lower price is better for every later selling day.
Since res starts at 0, negative profits are ignored and 0 is returned when no profit is possible.
The time complexity is O(n), since r passes through the list once, and the space complexity is O(1).
"""
