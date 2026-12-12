class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        run_c = 0
        max_c = 0

        for num in nums:
            if num == 1:
                run_c+=1
                max_c = max(run_c, max_c)
            else :
                run_c = 0
        return max_c