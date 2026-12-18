class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q, r = deque(),[]
        for i,x in enumerate(nums):
            while q and nums[q[-1]]<x:
                q.pop()
            q.append(i)
            if q[0]<=i-k:
                q.popleft()
            if i>=k-1:
                r.append(nums[q[0]])
        return r