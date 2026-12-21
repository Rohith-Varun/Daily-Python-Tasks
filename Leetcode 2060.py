from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def get_lengths(s: str, start: int):
            """Return list of (next_index, wildcard_length) for all digit partitions."""
            end = start
            while end < len(s) and s[end].isdigit():
                end += 1

            res = []

            def partitions(idx: int, cur_sum: int):
                if idx == end:
                    res.append((end, cur_sum))
                    return
                val = 0
                for nxt in range(idx + 1, end + 1):
                    val = val * 10 + int(s[nxt - 1])
                    partitions(nxt, cur_sum + val)

            partitions(start, 0)
            return res

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # Both strings fully consumed
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1 has a digit run -> expand any partition (diff increases)
            if i < n1 and s1[i].isdigit():
                for nxt_i, length in get_lengths(s1, i):
                    if dfs(nxt_i, j, diff + length):
                        return True
                return False

            # Case 2: s2 has a digit run -> expand any partition (diff decreases)
            if j < n2 and s2[j].isdigit():
                for nxt_j, length in get_lengths(s2, j):
                    if dfs(i, nxt_j, diff - length):
                        return True
                return False

            # Case 3: Both are letters (or one side ended)
            if diff == 0:
                if i < n1 and j < n2 and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False

            # s1 has net wildcard lead (diff > 0): s1's wildcards cover s2[j]
            if diff > 0:
                if j < n2 and dfs(i, j + 1, diff - 1):
                    return True
                return False

            # s2 has net wildcard lead (diff < 0): s2's wildcards cover s1[i]
            if i < n1 and dfs(i + 1, j, diff + 1):
                return True
            return False

        return dfs(0, 0, 0)
