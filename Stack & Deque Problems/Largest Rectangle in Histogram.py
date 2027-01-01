class Solution:
    def largestRectangleArea(self, arr: list[int]) -> int:
        stack = []  # stores indices of increasing bar heights
        max_area = 0
        n = len(arr)

        for i in range(n + 1):
        # Sentinel height 0 flushes all remaining bars at the end
            curr_h = arr[i] if i < n else 0

            while stack and arr[stack[-1]] >= curr_h:
                height = arr[stack.pop()]
                left = stack[-1] if stack else -1
                width = i - left - 1
                area = height * width
                if area > max_area:
                    max_area = area

            stack.append(i)

        return max_area
    
        