class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0]*2*n
        i = 0
        while(i<n):
            ans[i]=ans[i+n]=nums[i]
            i+=1
        return ans