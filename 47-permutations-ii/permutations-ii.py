class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        return [list(num) for num in set(permutations(nums))]