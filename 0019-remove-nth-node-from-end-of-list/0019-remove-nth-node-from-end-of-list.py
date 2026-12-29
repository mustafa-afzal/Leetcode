# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        curr = head
        size = 0
        while curr:
            size += 1
            curr = curr.next
        print(size)
        curr = head
        k = size - n
        if k == 0:
            return head.next
        while k - 1 > 0 and curr:
            print(curr.val)
            curr = curr.next
            k -= 1
        curr.next = curr.next.next
        return head
        