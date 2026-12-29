class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:

        res = []
        stack = []
        for i in range(len(prices) - 1, -1, -1):
            num = prices[i]
            while stack and stack[-1] > num:
                stack.pop()
            if stack:
                res.append(num - stack[-1])
            else:
                res.append(num)
            stack.append(num)

        return res[::-1]


class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:

        stack = []

        for i in range(len(prices)):
            num = prices[i]
            while stack and prices[stack[-1]] >= num:
                idx = stack.pop()
                prices[idx] -= num

            stack.append(i)

        return prices
