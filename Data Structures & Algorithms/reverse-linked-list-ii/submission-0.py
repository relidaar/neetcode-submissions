# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if not head.next or left == right:
            return head
        result = ListNode(next=head)
        leftBoundary = result
        for _ in range(left - 1):
            leftBoundary = leftBoundary.next
        middle = leftBoundary.next
        prev, current = None, middle
        for _ in range(right - left + 1):
            current.next, current, prev = prev, current.next, current
        leftBoundary.next, middle.next = prev, current
        return result.next