class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        for i in set(nums):
            if nums.count(i)>(len(nums)//2):
                return i
        return -1