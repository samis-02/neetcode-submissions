# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev=curr
        i=0
        while(curr):
            old_ahead=curr.next
            if (i==0):
                curr.next=None
            else:
                curr.next=prev
            prev=curr
            curr=old_ahead
            i+=1       
        return prev

