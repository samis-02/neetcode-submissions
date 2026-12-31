class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # [
        #   [1, 3, 5],
        #   [7, 9, 11]
        # ]

        l = 0
        m = len(matrix)
        n = len(matrix[0])
        r = m * n - 1
        
        while l <= r:
            mid = (l+r)//2 # 2
            mid_row = mid // n 
            mid_col = mid % n
            mid_elem = matrix[mid_row][mid_col]
            if mid_elem > target:
                r = mid - 1
            elif mid_elem < target:
                l = mid + 1
            else:
                return True
        
        return False


