class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        no_rep = 0
        one_rep = 0

        for x in t:
            if one_rep < n and s[one_rep] == x:
                one_rep += 1
            if no_rep < n:
                if one_rep < no_rep + 1:
                    one_rep = no_rep + 1
                if s[no_rep] == x:
                    no_rep += 1
            if one_rep == n:
                return True

        return False
