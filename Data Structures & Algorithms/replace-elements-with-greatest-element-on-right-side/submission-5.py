class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        ans = [0]*n
        # right most element in ans will be -1, so should start from right
        # invariant: at each iter, we will determine the max element among the ones to its right. We can keep the respective records for each index, in the ans array. So it will tell us the max among those up till that iteration.
        scout = n-1
        # [2,4,5,3,1,2] arr
        # [0,0,0,0,0,0] ans
        # scout = 5
        ans[scout]=-1
        # [0,0,0,0,0,-1] ans
        scout-=1
        # scout = 4
        while(scout>=0):            
            ans[scout]=max(arr[scout+1], ans[scout+1])
            # ans[5] = max(2, )
            scout-=1
        return ans

