class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        e,k = float('-inf') , 0
        for s,t in sorted(intervals,key = lambda x:x[1]):
            if s>=e:
                e,k = t,k+1
        return len(intervals)-k