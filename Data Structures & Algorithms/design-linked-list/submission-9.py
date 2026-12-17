class ListNode:
    def __init__(self, val=-1):
        self.val=val
        self.next=None
        self.prev=None

class MyLinkedList:
# ["MyLinkedList","addAtHead","addAtHead","addAtHead","addAtIndex","deleteAtIndex","addAtHead","addAtTail","get","addAtHead","addAtIndex","addAtHead"]
# [[],[7],[2],[1],[3,0],[2],[6],[4],[4],[4],[5,0],[6]]

    def __init__(self):
        self.size=0
        self.dummy=ListNode()
        self.tail=self.dummy

    def get(self, index: int) -> int:
        # 1->2
        if index>=self.size:
            return -1
        i=0
        curr=self.dummy
        while(i<=index):
            curr=curr.next
            i+=1
        return curr.val
        
    def addAtHead(self, val: int) -> None:
        new_head=ListNode(val)
        nxt=self.dummy.next
        self.dummy.next=new_head
        new_head.next=nxt
        if self.size==0:
            self.tail=new_head
        else:
            new_head.next.prev=new_head
        new_head.prev=self.dummy
        self.size+=1

    def addAtTail(self, val: int) -> None:
        new_tail=ListNode(val)
        self.tail.next=new_tail
        new_tail.prev=self.tail
        self.tail=new_tail
        self.size+=1        

    def addAtIndex(self, index: int, val: int) -> None:
        new_node=ListNode(val)
        if index>self.size:
            return
        # 1->2->3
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
        else:
            new_node.next.prev=new_node
        new_node.prev=curr
        self.size+=1

    def deleteAtIndex(self, index: int) -> None:
        # 1->2
        if index>=self.size:
            return
        i=0
        curr=self.dummy
        while(i<index):
            curr=curr.next
            i+=1
        self.size-=1
        curr.next=curr.next.next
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