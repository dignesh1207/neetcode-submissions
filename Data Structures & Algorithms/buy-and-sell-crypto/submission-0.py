class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        stack = []

        for x in range(len(prices)):
            for y in range(x+1,len(prices)):
                if prices[y]-prices[x] >= 0:
                    profit = prices[y]-prices[x] 
                    stack.append(profit)

        stack.sort()
        if stack:  # checks if stack is not empty
            return stack.pop(-1)
        return 0         

        