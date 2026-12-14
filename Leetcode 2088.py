class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        total = 0

        # 1. Standard pyramids (apex at top, expanding downward)
        dp = [[0] * n for _ in range(m)]
        for r in range(m - 1, -1, -1):
            for c in range(n):
                if grid[r][c] == 1:
                    if r + 1 < m:
                        left = dp[r + 1][c - 1] if c - 1 >= 0 else 0
                        mid = dp[r + 1][c]
                        right = dp[r + 1][c + 1] if c + 1 < n else 0
                        dp[r][c] = 1 + min(left, mid, right)
                    else:
                        dp[r][c] = 1
                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

        # 2. Inverse pyramids (apex at bottom, expanding upward)
        inv = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    if r - 1 >= 0:
                        left = inv[r - 1][c - 1] if c - 1 >= 0 else 0
                        mid = inv[r - 1][c]
                        right = inv[r - 1][c + 1] if c + 1 < n else 0
                        inv[r][c] = 1 + min(left, mid, right)
                    else:
                        inv[r][c] = 1
                    if inv[r][c] > 1:
                        total += inv[r][c] - 1

        return total
