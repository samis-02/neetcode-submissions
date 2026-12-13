# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        i=0
        curr=head
        prev=curr
        while(curr):
            next=curr.next
            if(i==0):
                curr.next=None
            else:
                curr.next=prev
            prev=curr
            curr=next
            i+=1
        return prev