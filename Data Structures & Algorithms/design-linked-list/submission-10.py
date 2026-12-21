class ListNode:
    def __init__(self, val):
        self.val=val
        self.next=None

class MyLinkedList:

    def __init__(self):
        self.dummy=ListNode(None)
        self.tail=self.dummy
        self.size=0

    def get(self, index: int) -> int:
        # 1->2
        if index>self.size-1:
            return -1
        i=0
        curr=self.dummy
        while(i<=index):
            curr=curr.next
            i+=1
        return curr.val
        

    def addAtHead(self, val: int) -> None:
        new_head=ListNode(val)
        if self.size==0:
            self.tail=new_head
        old_head = self.dummy.next
        self.dummy.next=new_head
        new_head.next=old_head
        self.size+=1

    def addAtTail(self, val: int) -> None:
        new_tail = ListNode(val)
        self.tail.next=new_tail
        self.tail=new_tail
        self.size+=1

    def addAtIndex(self, index: int, val: int) -> None:
        # 1->2->3->
        if index>self.size:
            return
        new_node = ListNode(val)
        i=0
        curr=self.dummy
        while(i<index):
            curr=curr.next
            i+=1
        nxt=curr.next
        curr.next=new_node
        new_node.next=nxt
        if i==self.size:
            self.tail=new_node
        self.size+=1

    def deleteAtIndex(self, index: int) -> None:
        # 1->2
        if index>self.size-1:
            return
        i=0
        curr=self.dummy
        while(i<index):
            curr=curr.next
            i+=1
        curr.next=curr.next.next
        self.size-=1
        if i==self.size:
            self.tail=curr

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)