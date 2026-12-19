class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        stack = []
        top3 = float('-inf')
        for i in reversed(nums):
            if i<top3:
                return True
            while stack and stack[-1]<i:
                top3 = stack.pop()
            stack.append(i)
        return False
