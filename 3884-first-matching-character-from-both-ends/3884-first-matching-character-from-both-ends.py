class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        res = -1 
        l = 0
        r = len(s) - 1
        n = len(s)
        while l <= r:
            if s[l] == s[n-1-l]:
                res = l
                break
            l += 1
            r -= 1
        return res
