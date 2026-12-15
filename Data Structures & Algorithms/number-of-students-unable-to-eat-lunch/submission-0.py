class ListNode:
    def __init__(self, val):
        self.val=val
        self.next=None

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # students=[1,1,0,0]
        # sandwiches=[0,1,0,1]
        strike=0
        while (sandwiches) :
            sa = sandwiches[0]
            st = students[0]
            # sa 0 st 1
            if sa==st:
                sandwiches.pop(0)
                students.pop(0)
                strike=0
            else:
                temp=students.pop(0)
                students.append(temp)
                # [0,0,1,1]
                strike+=1
                # strike=2
            if strike>=len(students):
                break
        return len(students)

