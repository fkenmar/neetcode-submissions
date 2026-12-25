# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        ahead = head
        behind = dummy
        

        for i in range(n):
            ahead = ahead.next
        while ahead:
            ahead = ahead.next
            behind = behind.next
        
        ahead = behind.next
        behind.next = ahead.next
        return dummy.next
        


        