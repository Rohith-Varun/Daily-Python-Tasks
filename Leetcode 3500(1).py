from collections import deque
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # Prefix sums (1-indexed)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]
        constant = k * total_cost

        # Monotonic deque storing lines (m, b) with strictly increasing slopes
        dq = deque()
        dp_next = 0  # dp[i + 1], initialized to dp[n] = 0

        for i in range(n - 1, -1, -1):
            # Insert line for j = i: m = -(pref_nums[i+1] + k), b = pref_nums[i+1]*pref_cost[i+1] + dp[i+1]
            pn = pref_nums[i + 1]
            m = -(pn + k)
            b = pn * pref_cost[i + 1] + dp_next

            # Maintain lower envelope: remove dq[-1] if x(dq[-2], dq[-1]) <= x(dq[-1], new)
            while len(dq) >= 2:
                m1, b1 = dq[-2]
                m2, b2 = dq[-1]
                if (b1 - b2) * (m - m2) <= (b2 - b) * (m2 - m1):
                    dq.pop()
                else:
                    break
            dq.append((m, b))

            # Query at strictly decreasing x = pref_cost[i]
            x = pref_cost[i]
            while len(dq) >= 2:
                m1, b1 = dq[0]
                m2, b2 = dq[1]
                if m1 * x + b1 >= m2 * x + b2:
                    dq.popleft()
                else:
                    break

            m_best, b_best = dq[0]
            dp_next = m_best * x + b_best + constant

        return dp_next
