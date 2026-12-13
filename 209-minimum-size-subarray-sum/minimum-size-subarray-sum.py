class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int: 
        result = float('inf')
        left = 0
        total = 0
        for right in range(len(nums)):
            total+=nums[right]
            while total>=target:
                result = min(result,right-left+1)
                total -=nums[left]
                left+=1
        return 0 if result == float('inf') else result
        