class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nxt = {}
        stack = []
        for i in nums2:
            while stack and stack[-1]<i:
                nxt[stack.pop()] = i
            stack.append(i)
        return [nxt.get(n,-1) for n in nums1]