class ListNode:
    def __init__(self, val):
        self.val=val
        self.next=None
        self.prev=None

class Deque:
    
    def __init__(self):
        self.dummy=ListNode(None)
        self.tail=self.dummy
        self.size=0

    def isEmpty(self) -> bool:
        return not self.size

    def append(self, value: int) -> None:
        new_tail=ListNode(value)
        if self.size==0:
            self.dummy.next=new_tail
            new_tail.prev=self.dummy
        else:
            old_tail=self.tail
            old_tail.next=new_tail
            new_tail.prev=old_tail
        self.tail=new_tail
        self.size+=1

    def appendleft(self, value: int) -> None:
        new_head=ListNode(value)
        if self.size==0:
            self.tail=new_head
            self.tail.prev=self.dummy
        else:
            old_head=self.dummy.next
            new_head.next=old_head
            old_head.prev=new_head
        self.dummy.next=new_head
        self.size+=1

    def pop(self) -> int:
        if self.size==0:
            return -1
        old_tail=self.tail
        val=old_tail.val
        self.size-=1
        if self.size==0:
            self.dummy.next=None
            self.tail=self.dummy
        else:
            new_tail=old_tail.prev
            new_tail.next=None
            self.tail=new_tail
        return val

    def popleft(self) -> int:
        if self.size==0:
            return -1
        old_head=self.dummy.next
        val=old_head.val
        self.size-=1
        if self.size==0:
            self.dummy.next=None
            self.tail=self.dummy
        else:
            new_head=old_head.next
            new_head.prev=old_head.prev
            self.dummy.next=new_head
        return val
        
