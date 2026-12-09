class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        prefix = 0
        prefix_arr=[0]
        for i in gain:
            prefix +=i
            prefix_arr.append(prefix)
        return max(prefix_arr)