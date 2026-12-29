# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        s=0
        e=len(pairs)-1
        def _mergeSort(pairs, s, e):
            
            def __merge(pairs, s, m, e):
                L = pairs[s:m+1]
                R = pairs[m+1:e+1]
                i = 0
                j = 0
                k = s

                while (i<len(L) and j<len(R)):
                    if L[i].key <= R[j].key:
                        pairs[k]=L[i]
                        i+=1
                    else:
                        pairs[k]=R[j]
                        j+=1
                    k+=1
                while i<len(L):
                    pairs[k]=L[i]
                    i+=1
                    k+=1
                while j<len(R):
                    pairs[k]=R[j]
                    j+=1
                    k+=1
                    

            m=(s+e)//2
            if e-s+1<=1:
                return pairs
            _mergeSort(pairs, s, m)
            _mergeSort(pairs, m+1, e)
            __merge(pairs, s, m, e)
            return pairs
        return _mergeSort(pairs, s, e)