class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for i in tokens:
            if i in ('+','-','/','*'):
                b,a = stack.pop(),stack.pop()                
                stack.append(a+b if i== '+' else a-b if i=='-' else a*b if i=='*' else int(a/b))
            else: 
                stack.append(int(i))
        return stack[0]