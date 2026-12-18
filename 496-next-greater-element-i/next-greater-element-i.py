class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nxt = {}
        stack = []
        for n in nums2:
            while stack and stack[-1]<n:
                nxt[stack.pop()]= n
            stack.append(n)
        return [nxt.get(n,-1)for n in nums1]