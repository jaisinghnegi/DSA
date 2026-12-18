class Solution:
    def canJump(self, nums: list[int]) -> bool:
        length = 0
        for i,x in enumerate(nums):
            if i>length:
                return False
            length= max(length,i+x)
        return True