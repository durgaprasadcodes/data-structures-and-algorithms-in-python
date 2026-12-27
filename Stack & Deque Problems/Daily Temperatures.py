class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        stack = []
        res = [0] * len(temperatures)

        for idx in range(len(temperatures) - 1, -1, -1):
            cur_temp = temperatures[idx]

            while stack and temperatures[stack[-1]] <= cur_temp:
                stack.pop()

            if stack:
                res[idx] = stack[-1] - idx

            stack.append(idx)

        return res
