class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def _distance(point):
            return point[0]**2 + point[1]**2

        def _helper(s, e):
            if e-s+1<=1:
                return
            pivot = points[e]
            left = s
            for i in range(s,e):
                if _distance(points[i]) < _distance(pivot):
                    points[i], points[left] = points[left], points[i]
                    left += 1
            
            points[e] = points[left]
            points[left] = pivot

            if left < k-1:
                _helper(left+1, e)
            elif left > k-1:
                _helper(s, left-1)
        
        s = 0
        e = len(points)-1
        _helper(s, e)
        return points[:k]


            
