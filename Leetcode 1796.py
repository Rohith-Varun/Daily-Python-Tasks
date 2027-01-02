class Solution:
    def secondHighest(self, s: str) -> int:
        found = False
        for d in "9876543210":
            if d in s:
                if found:
                    return int(d)
                found = True
        return -1
