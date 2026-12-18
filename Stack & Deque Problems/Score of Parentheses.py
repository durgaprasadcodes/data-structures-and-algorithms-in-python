class Solution:
    def scoreOfParentheses(self, s: str) -> int:

        stack = []
        for ch in s:
            if ch == "(":
                stack.append("(")
            else:
                if stack:
                    cur = 0
                    entered = False
                    while stack and stack[-1] != "(":
                        cur += stack.pop()
                        entered = True
                    if stack:
                        stack.pop()
                    if entered:
                        cur = 2 * cur
                    else:
                        cur += 1
                    stack.append(cur)

        return sum(stack)
