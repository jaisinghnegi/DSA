class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return sorted(nums) != sorted(set(nums))