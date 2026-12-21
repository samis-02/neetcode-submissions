class ListNode:
    def __init__(self, val):
        self.val=val
        self.next=None
        self.prev=None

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
        # dummy<=>1
        new_head=ListNode(val) # 2
        
        old_head = self.dummy.next # 1
        self.dummy.next=new_head # dummy->2
        new_head.prev=self.dummy # dummy<=>2
        new_head.next=old_head # dummy<=>2->1
        if self.size==0:
            self.tail=new_head
        else:
            old_head.prev=new_head # dummy<=>2<=>1
        self.size+=1

    def addAtTail(self, val: int) -> None:
        # dummy<=>1
        new_tail = ListNode(val) # 2
        self.tail.next=new_tail # dummy<=>1->2
        new_tail.prev=self.tail # dummy<=>1-t<=>2
        self.tail=new_tail # dummy<=>1<=>2-t
        self.size+=1

    def addAtIndex(self, index: int, val: int) -> None:
        # dummy<=>1
        if index>self.size:
            return
        new_node = ListNode(val) # 2
        i=0
        curr=self.dummy
        while(i<index): # idx=1
            curr=curr.next
            i+=1
        # curr = 1
        nxt=curr.next # nxt=None
        prev=curr.prev # prev=dummy
        curr.next=new_node
        # dummy<=>1->2
        new_node.next=nxt
        # dummy<=>1->2
        new_node.prev=curr
        # dummy<=>1<=>2
        if i==self.size:
            self.tail=new_node
        else:
            new_node.next.prev=new_node
        self.size+=1

    def deleteAtIndex(self, index: int) -> None:
        # dummy<=>1<=>2
        if index>self.size-1:
            return
        i=0
        curr=self.dummy
        while(i<index):
            curr=curr.next
            i+=1
        curr.next=curr.next.next
        # dummy->2
        # dummy<-1<=>2
        
        
        # dummy<=>2
        # dummy<-1->2
        self.size-=1
        if i==self.size:
            self.tail=curr
        else:
            curr.next.prev=curr

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)