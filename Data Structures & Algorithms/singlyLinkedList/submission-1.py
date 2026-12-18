class ListNode:
    def __init__(self, val):
        self.val=val
        self.next=None

class LinkedList:
    
    def __init__(self):
        self.dummy=ListNode(None)
        self.tail=self.dummy
        self.size=0
    
    def get(self, index: int) -> int:
        # 0->1->2
        if index>=self.size:
            return -1
        i=0
        curr=self.dummy
        while(i<=index):
            curr=curr.next
            i+=1
        return curr.val

    def insertHead(self, val: int) -> None:
        prev_head=self.dummy.next
        new_head=ListNode(val)
        self.dummy.next=new_head
        new_head.next=prev_head
        if self.size==0:
            self.tail=new_head
        self.size+=1

    def insertTail(self, val: int) -> None:
        new_tail=ListNode(val)
        self.tail.next=new_tail
        self.tail=new_tail
        self.size+=1

    def remove(self, index: int) -> bool:
        # 
        if index>=self.size:
            return False
        i=0
        curr=self.dummy
        while(i<index):
            curr=curr.next
            i+=1
        curr.next=curr.next.next
        self.size-=1
        if i==self.size:
            self.tail=curr
        return True
        

    def getValues(self) -> List[int]:
        i=0
        curr=self.dummy.next
        values=[]
        while (curr and i<self.size):
            values.append(curr.val)
            curr=curr.next
            i+=1
        return values
        
