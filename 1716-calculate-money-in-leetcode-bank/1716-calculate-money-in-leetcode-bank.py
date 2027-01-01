class Solution:
    def totalMoney(self, n: int) -> int:
        res = 0
        i = 1
        week = 0
        while i <= n:
            week = (i - 1) // 7
            day = (i - 1) % 7
            res += week + day + 1
            i += 1    
        return res
