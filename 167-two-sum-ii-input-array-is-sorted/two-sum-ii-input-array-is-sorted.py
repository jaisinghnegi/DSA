class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(numbers)):
            num = numbers[i]
            second = target - num
            if second in seen:
                return [seen[second]+1, i+1]
            seen[num] = i
                    
