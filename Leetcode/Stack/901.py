# https://leetcode.com/problems/online-stock-span/

class StockSpanner:

    def __init__(self):
        self.stack = []

    #howtowork
    #revision
    #implogic
    def next(self, price: int) -> int:
        span = 1

        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]

        self.stack.append([price, span])
        return span

    def next(self, price: int) -> int:
        print(f"stack =", self.stack)
        span = 1

        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]

        self.stack.append([price, span])
        return span

    # #TLE
    def next(self, price: int) -> int:
        self.stack.append(price)

        count = 0
        n = len(self.stack)
        for i in range(n, -1, -1):
            if price >= self.stack[i]:
                count += 1
            else:
                break

        return count


