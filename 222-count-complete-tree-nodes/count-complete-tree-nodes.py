# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        l_height , r_height = 0 , 0
        p , q = root,root
        while p:
            l_height +=1
            p = p.left
        while q:
            r_height +=1
            q=q.right
        if l_height == r_height:
            return (2**l_height - 1)
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
