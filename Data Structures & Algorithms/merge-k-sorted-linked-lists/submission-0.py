# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # lists=[[1,2,4],[1,3,5],[3,6]]
        if not lists or (len(lists)==1 and not lists[0]):
            return None
        s=0
        e=len(lists)-1
        def _mergeKLists(lists: List[Optional[ListNode]], s: int, e: int) -> Optional[ListNode] :

            def _merge2sorted(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:               
                dummy=ListNode()
                curr=dummy
                while(list1 and list2):
                    if list1.val <= list2.val:
                        curr.next=list1
                        list1=list1.next
                    else:
                        curr.next=list2
                        list2=list2.next
                    curr=curr.next
                if list1:
                    curr.next=list1
                else:
                    curr.next=list2
                return dummy.next
            
            if e-s+1<=1:
                return lists[s]
            elif e-s+1==2:
                return _merge2sorted(lists[s], lists[e])
            
            m=(s+e)//2
            L = _mergeKLists(lists, s, m)
            R = _mergeKLists(lists, m+1,e)
            return _merge2sorted(L, R)
        
        return _mergeKLists(lists, s, e)