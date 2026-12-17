class ListNode:
    def __init__(self, val):
        self.val=val
        self.next=None

class Queue:
    def __init__(self):
        self.left=None
        self.right=self.left
        self.size=0
    
    def enqueue(self, val: int):
        new_node=ListNode(val)
        if not self.right:
            self.left=self.right=new_node
        else:
            self.right.next=new_node
            self.right=self.right.next
        self.size+=1
    
    def dequeue(self)->int:
        if not self.left:
            return None
        val = self.left.val
        self.left=self.left.next
        if not self.left:
            self.right=None
        self.size-=1
        return val


class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # 1010-1100
        q_students = Queue()
        for student in students:
            q_students.enqueue(student)
        rotations=0
        sd_idx=0
        while q_students and rotations!=q_students.size:
            st = q_students.dequeue()
            if sandwiches[sd_idx]==st:
                sd_idx+=1
                rotations=0
            else:
                q_students.enqueue(st)
                rotations+=1
        return q_students.size


                      
        
