import copy
# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        ans=[]
        # pairs=[(5, "apple"), (2, "banana"), (9, "cherry")]
        if not pairs:
            return ans
        for i in range(1,len(pairs)):
            pairs_copy=copy.deepcopy(pairs)
            ans.append(pairs_copy)
            j=i-1
            while (j>=0 and pairs[j+1].key<pairs[j].key):
                pairs[j+1], pairs[j] = pairs[j], pairs[j+1]
                j-=1
        ans.append(pairs)
        return ans