class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if (
            hamsters == "H"
            or "HHH" in hamsters
            or hamsters.startswith("HH")
            or hamsters.endswith("HH")
        ):
            return -1
        return hamsters.count("H") - hamsters.count("H.H")
