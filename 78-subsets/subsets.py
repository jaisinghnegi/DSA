class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = [[]]
        for i in nums:
            result += [j+[i] for j in result]
        return result