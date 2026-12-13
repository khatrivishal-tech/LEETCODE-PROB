class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        ans = requests[0]
        n = len(requests)
        for i in range(1,n):
            ans += abs(requests[i-1]-requests[i])
        return ans