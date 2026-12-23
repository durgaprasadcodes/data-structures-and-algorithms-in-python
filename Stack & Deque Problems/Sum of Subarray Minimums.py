class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        stack = []
        res = 0
        arr.append(0)
        for i in range(len(arr)):
            while stack and arr[i] < arr[stack[-1]]:
                mid = stack.pop()  # 3
                left = stack[-1] if stack else -1  # 3
                res += arr[mid] * (mid - left) * (i - mid)

            stack.append(i)

        return res % (10**9 + 7)
