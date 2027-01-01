import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # piles=[1,4,3,2]
        # h=9
        L = 1
        R = max(piles) # 4
        while L <= R:
            mid = (L+R) // 2 # 1
            hours = 0
            for pile in piles: 
                time = math.ceil(pile / mid)
                hours += time # 6
            if hours <= h:
                R = mid - 1
            else:
                L = mid + 1
        return L
                                


