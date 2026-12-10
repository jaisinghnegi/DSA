class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        for i in range(len(numbers)):
            left , right = i+1 , len(numbers)-1
            second = target - numbers[i]
            while left <= right:
                mid = (left+right)//2
                if numbers[mid] == second:
                    return [i+1,mid+1]
                elif numbers[mid] < second:
                    left = mid + 1
                else:
                    right = mid - 1
        return []

                    
