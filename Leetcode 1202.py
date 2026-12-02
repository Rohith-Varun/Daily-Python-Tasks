class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

        for a, b in pairs:
            union(a, b)

        groups: dict[int, list[str]] = {}
        for i, ch in enumerate(s):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(ch)

        for chars in groups.values():
            chars.sort(reverse=True)

        return "".join(groups[find(i)].pop() for i in range(n))
