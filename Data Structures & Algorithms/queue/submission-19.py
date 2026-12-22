class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val=val
        self.next=next
        self.prev=prev

class Deque:
    
    def __init__(self):
        self.dummy=ListNode()
        self.tail=self.dummy
        self.size=0


    def isEmpty(self) -> bool:
        return not self.size
        

    def append(self, value: int) -> None:
        new_tail=ListNode(value)
        self.tail.next=new_tail
        new_tail.prev=self.tail
        self.tail=new_tail
        self.size+=1       

    def appendleft(self, value: int) -> None:
        new_head=ListNode(value)
        if self.size==0:
            self.dummy.next=new_head
            self.tail=new_head
        else:
            new_head.next=self.dummy.next
            self.dummy.next=new_head
            new_head.next.prev=new_head
        new_head.prev=self.dummy
        self.size+=1
        

    def pop(self) -> int:
        if self.size==0:
            return -1
        val = self.tail.val
        self.size-=1
        if self.size==0:
            self.dummy.next=None
            self.tail=self.dummy
        else:
            self.tail.prev.next=self.tail.next
            self.tail=self.tail.prev
        return val
        

    def popleft(self) -> int:
        if self.size==0:
            return -1
        val = self.dummy.next.val
        self.size-=1
        if self.size==0:
            self.dummy.next=None
            self.tail=self.dummy
        else:
            self.dummy.next=self.dummy.next.next
            self.dummy.next.prev=self.dummy
        return val


        
