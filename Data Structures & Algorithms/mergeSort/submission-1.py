# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        s = 0
        e = len(pairs)-1
        return divide(pairs, s, e)
    
def divide (pairs, s, e):
    if e-s+1 <= 1:
        return pairs[s:e+1]
    mid = (s+e) // 2
    L = divide(pairs, s, mid)
    R = divide(pairs, mid+1, e)
    return conquer(L, R)

def conquer (L, R):
    i = 0
    j = 0
    k = 0
    arr = [0]*(len(R)+len(L))
    while i < len(L) and j < len(R):
        if L[i].key <= R[j].key:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
    while i < len(L):
        arr[k] = L[i]
        i += 1
        k += 1
    while j < len(R):
        arr[k] = R[j]
        j += 1
        k += 1
    return arr

