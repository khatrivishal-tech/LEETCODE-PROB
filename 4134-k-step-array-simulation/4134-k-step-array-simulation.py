class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        up = [] 
        for num in nums:
            up.append(num)
        n = len(nums)
        for k in range(k):
            for i in range(n):
                if i > 0 and nums[i] > nums[i-1]:
                    up[i] += 1
                if i < n-1 and nums[i] <= nums[i+1]:
                    up[i] -= 1
            #nums = up.copy()
            for i in range(n):
                nums[i] = up[i]
        return nums   
