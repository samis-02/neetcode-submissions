class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        l=len(arr)
        ans=[-1]*l
        i=l-1 # 5
        while(i>=1):
            # [2,4,5,3,1,2]
            #            i
            # [0,0,0,0,0,-1]
            #         i-1  
            ans[i-1]=max(arr[i],ans[i])
            i-=1
        return ans
