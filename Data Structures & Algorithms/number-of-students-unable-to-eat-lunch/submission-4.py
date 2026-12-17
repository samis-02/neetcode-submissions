from collections import Counter

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        want_count = Counter(students)
        for sandwich in sandwiches:
            if want_count[sandwich]:
                want_count[sandwich]-=1
            else:
                return want_count[1]+want_count[0]
        return 0



