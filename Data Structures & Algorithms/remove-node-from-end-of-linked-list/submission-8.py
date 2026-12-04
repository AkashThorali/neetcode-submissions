# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1
        
        target = length - n
        
        if target == 0:
            return head.next
        
        prev = None
        curr = head
        after = curr.next
        index = 0

        while after:
            if index == target:
                prev.next = after
            prev = curr
            curr = after
            after = after.next
            index += 1
        
        if target == length - 1:
            prev.next = after
        return head


        
        



        


        
            
