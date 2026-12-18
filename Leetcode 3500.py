from itertools import accumulate
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        # C-speed prefix sums (1-indexed)
        pref_nums = list(accumulate(nums, initial=0))
        pref_cost = list(accumulate(cost, initial=0))

        n = len(nums)
        constant = k * pref_cost[n]

        # Parallel lists avoid tuple allocation & unpacking overhead
        ms = []
        bs = []
        head = 0
        dp_next = 0

        for i in range(n - 1, -1, -1):
            pn = pref_nums[i + 1]
            pc_next = pref_cost[i + 1]
            m = -(pn + k)
            b = pn * pc_next + dp_next

            # Maintain lower envelope using integer cross-multiplication
            while len(ms) - head >= 2:
                m1 = ms[-2]
                b1 = bs[-2]
                m2 = ms[-1]
                b2 = bs[-1]
                if (b1 - b2) * (m - m2) <= (b2 - b) * (m2 - m1):
                    ms.pop()
                    bs.pop()
                else:
                    break

            ms.append(m)
            bs.append(b)

            # Query at strictly decreasing x = pref_cost[i]
            x = pref_cost[i]
            while len(ms) - head >= 2:
                if ms[head] * x + bs[head] >= ms[head + 1] * x + bs[head + 1]:
                    head += 1
                else:
                    break

            dp_next = ms[head] * x + bs[head] + constant

        return dp_next
