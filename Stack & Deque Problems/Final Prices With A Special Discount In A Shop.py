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
