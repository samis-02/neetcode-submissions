# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # n=3
        # bad=2
        L = 1
        R = n

        while L <= R:
            mid = (L+R) // 2
            if isBadVersion(mid):
                R = mid - 1
            else:
                L = mid + 1

        return L