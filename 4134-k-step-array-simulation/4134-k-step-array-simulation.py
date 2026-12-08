class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        up = [] 
        for num in nums:
            up.append(num)
        n = len(nums)
        for k in range(1,k+1):
            for i in range(n):
                if i > 0 and nums[i] > nums[i-1]:
                    up[i] += 1
                if i < n-1 and nums[i] <= nums[i+1]:
                    up[i] -= 1
            nums = up.copy()
        return nums   
