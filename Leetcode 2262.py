import numpy as np

class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        a = np.frombuffer(s.encode(), dtype=np.uint8)

        # group equal letters together, keeping index order
        order = np.argsort(a, kind="stable")
        same = a[order[1:]] == a[order[:-1]]

        # previous occurrence of each character (-1 if none)
        prev = np.full(n, -1, dtype=np.int64)
        prev[order[1:][same]] = order[:-1][same]

        i = np.arange(n, dtype=np.int64)
        return int(((i - prev) * (n - i)).sum())