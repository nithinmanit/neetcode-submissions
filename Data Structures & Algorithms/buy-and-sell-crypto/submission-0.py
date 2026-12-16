class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        h = l+1
        p = 0
        while l<h and h < len(prices):
            if prices[h]<prices[l]:
                l = h
                h+=1
            elif prices[l] > prices[h]:
                l += 1
                h = l+1
            else:
                p = max(p , prices[h] - prices[l])
                h += 1
        return p
