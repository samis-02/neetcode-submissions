import copy

class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        ans = []

        def sort_first(n):                  # promise: the first n pairs end up sorted
            if n == 0:                      # base case: nothing to sort
                return
            sort_first(n - 1)               # trust it: the first n-1 are now sorted

            j = n - 2                       # your while loop, unchanged
            while j >= 0 and pairs[j+1].key < pairs[j].key:
                pairs[j+1], pairs[j] = pairs[j], pairs[j+1]
                j -= 1
            ans.append(copy.copy(pairs))    # save the state after this insertion

        sort_first(len(pairs))
        return ans
