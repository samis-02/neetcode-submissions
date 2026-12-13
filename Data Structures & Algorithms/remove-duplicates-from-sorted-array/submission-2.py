class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            # [1]
            return n
        
        sc = 0 # scout
        wp = sc+1 # writing_pos
        curr_no = nums[sc]
        while(sc<n):
            if curr_no < nums[sc]:
                curr_no = nums[sc]
                nums[wp] = curr_no
                wp+=1
            sc+=1
        return wp
