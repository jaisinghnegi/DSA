class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = set(nums)
        longest_len = 0
        for num in nums:
            if num - 1 not in nums:
                current_num = num
                current_len = 1
                while current_num + 1 in nums:
                    current_num += 1
                    current_len += 1
                longest_len = max(longest_len, current_len)
        return longest_len