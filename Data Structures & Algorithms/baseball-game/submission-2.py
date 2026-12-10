class Solution:
    def calPoints(self, operations: List[str]) -> int:
        n = len(operations) # 6
        s = []
        i = 0
        ans_sum = 0
        # ["1","2","+","C","5","D"]
        while(i<n):
            op = operations[i]
            # 1
            if (op == 'C'):
                s.pop()
            elif (op == '+'):
                s.append(s[-1]+s[-2])
            elif (op == 'D'):
                s.append(s[-1]*2)
            else : 
                s.append(int(op))
                # [1,2,5,10]
            i+=1
        
        while (s):
            ans_sum += int(s.pop())
        return ans_sum
