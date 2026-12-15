class Solution:
    def isValid(self, s: str) -> bool:
        pair = {')':'(',']':'[','}':'{'}
        lst = []
        for i in s:
            if i in pair:
                if not lst or lst[-1]!=pair[i]:
                    return False
                lst.pop()
            else:
                lst.append(i)
        return not lst