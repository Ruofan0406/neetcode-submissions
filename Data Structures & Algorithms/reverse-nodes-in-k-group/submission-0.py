# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        groupprev = dummy

        while True:
            kth = groupprev

            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            
            groupnext = kth.next

            prev = groupnext
            curr = groupprev.next

            while curr != groupnext:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            oldgroupstart = groupprev.next

            groupprev.next = kth
            groupprev = oldgroupstart