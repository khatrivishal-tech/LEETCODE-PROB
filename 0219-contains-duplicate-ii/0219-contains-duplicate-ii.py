class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        dic = {}
        for idx , ele in enumerate(nums):
            if ele in dic and idx - dic[ele] <= k:
                return True
            dic[ele] = idx
        return False