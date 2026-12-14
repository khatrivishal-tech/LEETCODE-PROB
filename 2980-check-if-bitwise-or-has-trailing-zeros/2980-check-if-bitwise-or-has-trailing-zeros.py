class Solution:
    def hasTrailingZeros(self, nums: List[int]) -> bool:
        evencnt = 0
        for i in nums:
            if i % 2 == 0:
                evencnt += 1
        if evencnt >= 2:
            return True
        else:
            return False
