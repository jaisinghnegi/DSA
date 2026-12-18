import re

class Solution:
    def decodeString(self, s: str) -> str:
        st = [["",1]]
        n = 0
        for i in s:
            if i.isdigit():
                n = n*10 + int(i)
            elif i == '[':
                st.append(["",n])
                n=0
            elif i == "]":
                t,k = st.pop()
                st[-1][0]+=t*k
            else:
                st[-1][0]+=i
        return st[0][0]
