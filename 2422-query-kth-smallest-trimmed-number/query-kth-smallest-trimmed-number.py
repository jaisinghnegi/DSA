class Solution:
    def smallestTrimmedNumbers(self, nums: list[str], queries: list[list[int]]) -> list[int]:
        return [sorted(range(len(nums)) , key = lambda i: nums[i][-t:])[k-1] for k,t in queries]