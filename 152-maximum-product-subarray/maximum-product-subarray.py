class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        high = low = best = nums[0]
        for n in nums[1:]:
            options = (n,high*n,low*n)
            high , low = max(options) , min(options)
            best = max(best,high)
        return best