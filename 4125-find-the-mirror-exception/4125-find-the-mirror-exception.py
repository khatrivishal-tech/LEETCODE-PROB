def reverse(num):
    r = 0
    while num != 0:
        d = num % 10
        r = r * 10 + d
        num = num // 10
    return r
class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        ans = -1 
        s = set(nums)
        for num in nums:
            rev = reverse(num)
            if rev not in s:
                ans = num
        return ans