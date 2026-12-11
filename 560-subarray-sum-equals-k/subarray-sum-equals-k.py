class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curr_sum = 0
        res = 0
        seen_sums = {0: 1}
        for num in nums:
            curr_sum += num
            diff = curr_sum - k
            if diff in seen_sums:
                res += seen_sums[diff]
            seen_sums[curr_sum] = seen_sums.get(curr_sum, 0) + 1
        return res
