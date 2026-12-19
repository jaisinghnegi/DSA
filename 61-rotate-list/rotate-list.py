# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        v = []
        n = head
        while n:
            v.append(n.val)
            n = n.next
        if not v: 
            return head
        k%=len(v)
        v = v[-k:] + v[:-k]
        n = head
        for x in v:
            n.val = x
            n = n.next
        return head