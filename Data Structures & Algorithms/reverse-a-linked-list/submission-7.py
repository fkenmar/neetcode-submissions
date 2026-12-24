# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        while curr != None:
            # assign the next label 
            # prev -> curr -> next
            next = curr.next
            
            # reverse the edges
            # prev <- curr  next
            curr.next = prev

            # move forward
            # () <- (prev)  (curr,next)
            prev = curr
            curr = next

            # when reiterated it normalizes back to
            # prev -> curr -> next
        
        # since curr ends when it is None, the Node before None is the last node which is assigned to prev
        return prev



            
