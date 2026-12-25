"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        seen = {}
        cloneHead = Node(0)
        res = cloneHead

        counter = 0

        curr = head
        while curr:
            res.next = Node(curr.val)
            res = res.next

            seen[curr] = res

            curr = curr.next
        
        curr = head

        while curr:
            if curr.random:
                seen[curr].random = seen[curr.random]
            curr = curr.next
        
        return cloneHead.next
            

            
        
            

        


        


        