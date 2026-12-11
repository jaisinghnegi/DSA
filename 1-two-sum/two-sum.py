class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            num = nums[i]
            second = target - num
            if second in seen:
                return [seen[second], i]
            seen[num] = i