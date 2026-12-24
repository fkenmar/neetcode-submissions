# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        l1,l2,fast = head,head,head
        while fast and fast.next:
            fast = fast.next.next
            l2 = l2.next
        
        prev,curr = None,l2
        while curr:
            next = curr.next

            curr.next = prev
            prev = curr
            curr = next
        
        
        l2 = prev

        while l2 and l2.next:
            dummy_l2 = l2
            dummy_l1 = l1

            l2 = l2.next
            l1 = l1.next

            dummy_l1.next = dummy_l2
            dummy_l2.next = l1
        
        res = []
        curr = head
        while curr:
            res.append(curr.val)
            curr = curr.next

        return 
        
            
                
                

        