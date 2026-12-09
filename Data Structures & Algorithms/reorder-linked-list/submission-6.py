# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast = head
        slow = head
        dummy=ListNode()
        tail=dummy
        while(fast and fast.next):
            fast = fast.next.next
            slow = slow.next
        # reverse fast
        prev,curr = None,slow.next
        slow.next = None

        while(curr):
            next_temp = curr.next
            curr.next = prev
            prev = curr
            curr = next_temp
        
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2


           
            


        