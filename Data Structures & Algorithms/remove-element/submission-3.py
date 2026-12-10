class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # [0,1,2,2,3,0,4,2] val = 2
        # keep swapping at each step -> loop invariant - at every iteration, where the swappointer is, that no. is non val
        scout = swap_pos = 0
        
        def _swap (nums, swap_pos, scout):
            temp = nums[swap_pos]
            nums[swap_pos] = nums[scout]
            nums[scout] = temp
            return nums
        
        while (scout <= len(nums)-1):
            if nums[scout] != val:
                nums = _swap(nums, swap_pos, scout)
                swap_pos+=1
            scout+=1
        
        return swap_pos
