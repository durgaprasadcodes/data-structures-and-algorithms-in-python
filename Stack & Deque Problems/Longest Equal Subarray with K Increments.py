from collections import deque


class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        dq = deque()
        cur_sum = 0
        l = 0
        ans = 0

        for r in range(len(arr)):
            cur_sum += arr[r]

            while dq and arr[dq[-1]] < arr[r]:
                dq.pop()

            dq.append(r)

            while arr[dq[0]] * (r - l + 1) - cur_sum > k:
                cur_sum -= arr[l]

                if dq[0] == l:
                    dq.popleft()

                l += 1

            ans = max(ans, r - l + 1)

        return ans


# print(s.longestEqualK([2, 2, 4], k=10))
