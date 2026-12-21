from collections import Counter

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        counts = Counter(students)
        # 1000 st
        # 0101
        # {0 : 0
        #  1 : 1}

        for sandwich in sandwiches:
            if counts[sandwich]:
                counts[sandwich]-=1
            else:
                return counts[0]+counts[1]
        return counts[0]+counts[1]
        
        