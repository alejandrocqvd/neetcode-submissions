# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        curr = dummy.next

        hops = 0
        while curr:
            if hops == k - 1:
                tmp = prev.next
                tmp2 = curr.next

                curr.next = None

                newHead = self.reverseLinkedList(tmp)

                tmp.next = tmp2
                prev.next = newHead

                curr = tmp2
                prev = tmp
                hops = 0
            else:
                curr = curr.next
                hops += 1

        return dummy.next

    def reverseLinkedList(self, head):
        prev, curr = None, head

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        return prev
        