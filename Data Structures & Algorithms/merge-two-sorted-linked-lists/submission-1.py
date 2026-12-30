# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1

        dummy = ListNode() # seat 0. reference point on where to start for current
        current = dummy

        pointer1 = list1
        pointer2 = list2

        while pointer1 and pointer2:
            if pointer1.val <= pointer2.val:
                current.next = pointer1
                pointer1 = pointer1.next
                current = current.next

            else:
                current.next = pointer2
                pointer2 = pointer2.next
                current = current.next

        if pointer1:
            current.next = pointer1
        else:
            current.next = pointer2

        return dummy.next # returns the next seat from the dummy seat(0). since its a linked list, the next val here, which is seat 1 chains in and prints the remaining list

            