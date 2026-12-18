class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        path = []
        def backtrack(start,remain,path):
            if remain == 0:
                result.append(path[:])
                return
            if remain<0:
                return
            for i in range(start,len(candidates)):
                path.append(candidates[i])
                backtrack(i,remain - candidates[i],path)
                path.pop()
        backtrack(0,target,path)
        return result
