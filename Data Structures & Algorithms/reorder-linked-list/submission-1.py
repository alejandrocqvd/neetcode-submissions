# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    # TC: O(n)
    # SC: O(1)
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find mid point of list and split
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None

        # Reverse second half
        prev, curr = None, second
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        # Merge two halves
        left, right = head, prev
        while right:
            tmpL, tmpR = left.next, right.next
            left.next = right
            right.next = tmpL
            left = tmpL
            right = tmpR
        