# http://leetcode.com/problems/final-prices-with-a-special-discount-in-a-shop/

class Solution:
    #howtowork 
    #revision 
    #implogic
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans = prices.copy()
        stack = []

        for j, price in enumerate(prices):
            while stack and prices[stack[-1]] >= price:
                i = stack.pop()
                ans[i] -= price
            stack.append(j)
         
        return ans

    def finalPrices(self, prices: list[int]) -> list[int]:
        ans = []
        n = len(prices)

        for i in range(n):
            flag = False
            for j in range(i+1, n):
                if prices[i] > prices[j]:
                    ans.append(prices[i] - prices[j])
                    flag = True
                    break

            if not flag:
                ans.append(prices[i])
        
        return ans

sol = Solution()
print(sol.finalPrices(prices = [8,4,6,2,3]))