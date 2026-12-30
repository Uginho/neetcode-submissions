# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None # val after head
        current = head # the current head which is node0

        while current: # while there is values at current
            next = current.next # save current.next (node1) in the next variable
            current.next = prev # flips pointer direction
            prev = current # previous is now node0
            current = next # current is now node 1

        return prev
