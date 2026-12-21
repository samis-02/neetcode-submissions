from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        q = deque(students)
        rotations=0
        sd_idx=0
        while (q and rotations<=len(q)):
            if sandwiches[sd_idx]==q[0]:
                q.popleft()
                sd_idx+=1
                rotations=0
            else:
                q.append(q.popleft())
                rotations+=1
        return len(q)
        