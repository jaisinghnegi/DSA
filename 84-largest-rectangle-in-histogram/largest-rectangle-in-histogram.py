class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack= []
        best = 0
        heights += [0]
        for i,x in enumerate(heights):
            while stack and heights[stack[-1]]>x:
                h=heights[stack.pop()] 
                w= i-stack[-1]-1 if stack else i
                best = max(best,h*w)
            stack.append(i)
        return best



