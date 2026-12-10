class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        result = []
        for i in nums:
            result.append(i*i)
        return sorted(result)

