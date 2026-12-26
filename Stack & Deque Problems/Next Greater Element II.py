class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        stack = []
        res = []

        for i in range(2 * n - 1, -1, -1):
            num = nums[i % n]

            while stack and stack[-1] <= num:
                stack.pop()

            if i < n:
                res.append(stack[-1] if stack else -1)

            stack.append(num)

        return res[::-1]
