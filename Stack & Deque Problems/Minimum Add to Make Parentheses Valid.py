class Solution:

    def minAddToMakeValid(self, s: str) -> int:

        count = neg = 0
        for ch in s:
            if ch == ")":
                count -= 1
                if count < 0:
                    neg += 1
                    count = 0
            else:
                count += 1

        return count + neg
