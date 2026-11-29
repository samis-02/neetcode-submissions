class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        w = 0
        s = 0
        l = len(nums)
        
        while(s<=l-1):
            if nums[w]==nums[s]:
                s+=1
            else:
                w+=1
                nums[w]=nums[s]
                s+=1
        return w+1