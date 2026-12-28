class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # 1. Mark coverage from existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # 2. Build boolean/count coverage array via prefix sums
        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0

        # 3. Greedily place new bulbs (radius 1) on uncovered positions
        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
                continue
            ans += 1
            pos = min(n - 1, i + 1)  # covers [pos - 1, pos + 1]
            i = pos + 2

        return ans
