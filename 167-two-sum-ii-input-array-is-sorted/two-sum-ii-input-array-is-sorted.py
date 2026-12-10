class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left , right = 0 , len(numbers)-1
        while left < right:
            res_sum = numbers[left] + numbers[right]
            if res_sum == target :
                return [left + 1, right+1]
            elif res_sum < target:
                left += 1
            else:
                right -= 1

                    
