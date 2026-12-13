class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = [asteroids[0]]

        for num in asteroids[1:]:

            if stack and stack[-1] > 0 and num < 0:
                while stack and stack[-1] < abs(num):
                    if stack[-1] < 0:
                        break
                    stack.pop()
                if stack and stack[-1] == abs(num):
                    stack.pop()
                elif not stack or stack[-1] < 0:
                    stack.append(num)
            else:
                stack.append(num)

        return stack
