class Solution:
    def removeKdigits(self, nums: str, k: int) -> str:

        if len(nums) == k:
            return "0"

        stack = []
        for num in nums:
            while k and stack and stack[-1] > num:
                stack.pop()
                k -= 1
            stack.append(num)
        while k != 0:
            stack.pop()
            k -= 1

        if len(stack) == 1:
            return stack[0]

        res_int = ""
        for num in stack:
            if res_int == "" and num == "0":
                continue
            res_int += num

        return res_int if res_int else "0"
