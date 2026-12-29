class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:

        stack = []
        ans = 0
        arr.append(0)
        for i in range(len(arr)):
            while stack and arr[stack[-1]] > arr[i]:
                mid = stack.pop()
                ans += arr[mid] * (mid - (stack[-1] if stack else -1)) * (i - mid)
            stack.append(i)
        return ans % (10**9 + 7)
