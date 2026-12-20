import sys
sys.setrecursionlimit(100000)

class Solution:
    def isBalanced(self, root):
        def h(n):
            if not n:
                return 0
            l = h(n.left)
            if l < 0:
                return -1
            r = h(n.right)
            if r < 0 or abs(l - r) > 1:
                return -1
            return 1 + max(l, r)
        return h(root) >= 0
