# If this solution helped you consider giving it an upvote
class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        num = 0
        s += "+"
        prev_op = "+"
        for ch in s:

            if ch == " ":
                continue
            elif ch.isdigit():
                num = num * 10 + int(ch)
            elif ch in "*/+-":
                if prev_op == "+":
                    stack.append(num)
                elif prev_op == "-":
                    stack.append(-num)
                elif prev_op == "*":
                    stack.append(stack.pop() * num)
                else:
                    stack.append(int(stack.pop() / num))
                num = 0
                prev_op = ch

        return sum(stack)
