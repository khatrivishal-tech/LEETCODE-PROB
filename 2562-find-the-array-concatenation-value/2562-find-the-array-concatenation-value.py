class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        res = 0
        i = 0 
        j = len(nums) - 1
        while i <= j:
            if i == j:
                res += nums[i]
                i += 1
                j -= 1
            else:
                s = str(nums[i])+str(nums[j])
                res += int(s)
                i += 1
                j -= 1
        return res