class Solution:
    def subArrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        # Sum of subarray minimums
        stack = []
        min_sum = 0
        for i in range(n + 1):
            cur = arr[i] if i < n else float("-inf")
            while stack and cur < arr[stack[-1]]:
                mid = stack.pop()
                left = stack[-1] if stack else -1
                min_sum += arr[mid] * (mid - left) * (i - mid)
            stack.append(i)

        # Sum of subarray maximums
        stack = []
        max_sum = 0
        for i in range(n + 1):
            cur = arr[i] if i < n else float("inf")
            while stack and arr[stack[-1]] < cur:
                mid = stack.pop()
                left = stack[-1] if stack else -1
                max_sum += arr[mid] * (mid - left) * (i - mid)
            stack.append(i)

        return max_sum - min_sum
