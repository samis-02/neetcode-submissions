import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # piles=[1,4,3,2]
        # h=9
        L = 1
        R = max(piles) # 4
        min_hours = math.inf
        while L <= R:
            mid = (L+R) // 2 # 1
            hours = 0
            for pile in piles: 
                mod = math.ceil(pile / mid)
                hours += mod # 6
            
            if hours <= h:
                min_hours = min(hours, min_hours)
                R = mid - 1
            else:
                L = mid + 1
        return L
                                


