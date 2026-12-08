# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        size = self.getSize(head)
        if size <= 2:
            return
        secondHalf = self.divideInHalf(head, size)
        secondHalf = self.reverse(secondHalf)
        self.merge(head, secondHalf)

    def toString(self, head):
        result = []
        while head:
            result.append(head.val)
            head = head.next
        return result

    def getSize(self, head):
        size = 0
        while head:
            size += 1
            head = head.next
        return size

    def divideInHalf(self, head, size):
        middle = (size - 1) // 2
        current = head
        while middle:
            current = current.next
            middle -= 1
        secondHalf, current.next = current.next, None
        return secondHalf

    def reverse(self, head):
        prev = None
        while head:
            head.next, head, prev = prev, head.next, head
        return prev

    def merge(self, first, second):
        prev, current = None, first
        while current and second:
            mergedElement = second
            second = second.next
            mergedElement.next = current.next
            prev = current
            current = current.next
            prev.next = mergedElement
        if second:
            prev.next = second        