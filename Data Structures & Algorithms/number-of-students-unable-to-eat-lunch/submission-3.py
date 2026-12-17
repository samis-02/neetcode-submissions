from collections import Counter

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        want_count = Counter(students)
        for sandwich in sandwiches:
            if sandwich==0 and want_count[0]:
                want_count[0]-=1
            elif sandwich==1 and want_count[1]:
                want_count[1]-=1
            else:
                return want_count[1]+want_count[0]
        return 0



