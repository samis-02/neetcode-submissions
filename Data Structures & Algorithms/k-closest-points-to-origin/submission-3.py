class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def _distance(point):
            return point[0]**2 + point[1]**2
        
        s = 0
        e = len(points)-1

        while s < e:
            pivot = points[e]
            left = s

            for i in range(s, e):
                if _distance(points[i]) < _distance(pivot):
                    points[left], points[i] = points[i], points[left]
                    left += 1
            points[e] = points[left]
            points[left] = pivot

            if left > k-1:
                e = left-1
            else:
                s = left+1

        return points[:k]


            
