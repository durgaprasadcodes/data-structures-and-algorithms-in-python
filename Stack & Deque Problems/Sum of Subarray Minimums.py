class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:

        stack = []
        prev_small_vals = []
        n = len(arr)

        for i in range(n):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            if stack:
                prev_small_vals.append(stack[-1])
            else:
                prev_small_vals.append(-1)
            stack.append(i)

        stack = []
        next_small_vals = [n] * n

        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            if stack:
                next_small_vals[i] = stack[-1]

            stack.append(i)

        MOD = 10**9 + 7
        result = 0

        for i in range(n):

            left = i - prev_small_vals[i]
            right = next_small_vals[i] - i

            result += arr[i] * left * right

        return result % MOD
