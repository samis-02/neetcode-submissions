from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # 1010-1100
        q_students = deque(students)
        rotations=0
        sd_idx=0
        while q_students and rotations<len(q_students):
            if sandwiches[sd_idx]==q_students[0]:
                q_students.popleft()
                sd_idx+=1
                rotations=0
            else:
                q_students.append(q_students.popleft())
                rotations+=1
        return len(q_students)


                      
        
