class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        sc=0
        w=0
        while(sc<len(nums)):
            # nums=[0,1,2,2,3,0,4,2]
            # val=2
            if nums[sc]!=val:
                nums[sc], nums[w] = nums[w], nums[sc]
                w+=1
            sc+=1
        return w