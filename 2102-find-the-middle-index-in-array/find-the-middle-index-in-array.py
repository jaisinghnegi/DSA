class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        result = []
        for i in range(len(nums)):
            left = sum(nums[:i])
            right = sum(nums[i+1:])
            if left == right:
                result.append(i)
        if len(result)>0:
            return min(result)
        return -1
            