class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class MyLinkedList:
# ["MyLinkedList","addAtHead","addAtHead","addAtHead","addAtIndex","deleteAtIndex","addAtHead","addAtTail","get","addAtHead","addAtIndex","addAtHead"]
# [[],[7],[2],[1],[3,0],[2],[6],[4],[4],[4],[5,0],[6]]

    def __init__(self):
        self.dummy = ListNode()
        self.tail = self.dummy
        self.size=0

    def get(self, index: int) -> int:
        # dummy->[]-tail
        # get(0)
        i=0
        curr=self.dummy.next
        while(i<index):
            if i>=self.size:
                return -1
            curr=curr.next
            i+=1
        if i>=self.size:
            return -1
        return curr.val


    def addAtHead(self, val: int) -> None:
        new_head = ListNode(val)
        new_head.next=self.dummy.next
        self.dummy.next=new_head
        if self.size==0:
            self.tail=new_head
        self.size+=1        

    def addAtTail(self, val: int) -> None:
        new_tail = ListNode(val)
        self.tail.next=new_tail
        self.tail=new_tail
        self.size+=1

    def addAtIndex(self, index: int, val: int) -> None:
        # dummy->[1]
        # addAt([1, 5])
        # ideally: dummy->[1]
        new_node=ListNode(val)
        i=0
        curr=self.dummy
        while(i<index):
            if i>=self.size:
                return
            curr=curr.next
            i+=1
        if i==self.size:
            self.tail=new_node
        temp=curr.next
        curr.next=new_node
        new_node.next=temp
        self.size+=1

    def deleteAtIndex(self, index: int) -> None:
        i=0
        # dummy->[1]-tail
        # deleteAt(1)
        curr=self.dummy
        # dummy-curr->[1]-tail
        while(i<index):
            if i>=self.size:
                return
            curr=curr.next
            # dummy->curr-[1]-tail
            i+=1
        if i==self.size:
            return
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