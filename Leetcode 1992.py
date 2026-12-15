class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])
        res: list[list[int]] = []
        append = res.append

        for r1 in range(m):
            row1 = land[r1]
            for c1 in range(n):
                if row1[c1] == 1:
                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    c2 = c1
                    while c2 + 1 < n and row1[c2 + 1] == 1:
                        c2 += 1

                    append([r1, c1, r2, c2])

                    width = c2 - c1 + 1
                    zero_slice = [0] * width
                    for r in range(r1, r2 + 1):
                        land[r][c1 : c2 + 1] = zero_slice

        return res
