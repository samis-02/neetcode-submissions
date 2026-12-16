# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode()
        # Its all about knowing what will be the behaviour of which arrow in case of LL
        tail=dummy
        dummy.next=tail
        while(list1 and list2):
        # While there exists something to compare, execute —
        # else, we have exhausted one of the lists.
        # Essentially, we keep switching between the lists.  
            if (list1.val<=list2.val):
                tail.next=list1
                tail=list1
                list1=list1.next
            else:
                tail.next=list2
                tail=list2
                list2=list2.next
                
        if list1:
            tail.next=list1
            return dummy.next
        elif list2:
            tail.next=list2
            return dummy.next
        else:
            return None
        