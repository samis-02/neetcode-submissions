class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # [1,2]
        w = 0
        s = 0
        l = len(nums) # 5
        
        while(s<=l-1):
            # w = 2 s = 4
            if nums[w]==nums[s]:
                s+=1 # 1
            else:
                w+=1
                nums[w]=nums[s]
                s+=1
    
        return w+1