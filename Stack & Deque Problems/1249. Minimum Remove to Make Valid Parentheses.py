class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:

        stack = []
        cnt = 0
        for ch in s:
            if ch == "(":
                stack.append("(")
                cnt += 1
            elif ch == ")":
                if cnt > 0:
                    stack.append(")")
                    cnt -= 1
            else:
                stack.append(ch)

        res = []
        for ch in stack[::-1]:
            if ch == "(" and cnt > 0:
                cnt -= 1
            else:
                res.append(ch)

        return "".join(res[::-1])
