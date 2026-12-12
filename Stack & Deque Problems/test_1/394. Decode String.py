class Solution:

    def decodeString(self, s: str) -> str:

        nums = []
        chars = []
        num = 0

        for ch in s:
            if ch == "]":
                cur = []
                while chars and chars[-1] != "[":
                    cur.append(chars.pop())
                chars.pop()
                chars.append(nums.pop() * ("".join(cur[::-1])))

            elif ch.isdigit():
                num = num * 10 + int(ch)

            else:
                chars.append(ch)
                if num != 0:
                    nums.append(num)
                    num = 0

        return "".join(chars)
