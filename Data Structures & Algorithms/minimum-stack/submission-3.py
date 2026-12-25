class MinStack:

    def __init__(self):
        self.s=[]
        self.sm=[]

    def push(self, val: int) -> None:
        self.s.append(val)
        if self.sm:
            if val <= self.sm[-1]:
                self.sm.append(val)
        else:
            self.sm.append(val)

    def pop(self) -> None:
        popped = self.s.pop()
        if popped==self.sm[-1]:
            self.sm.pop()

    def top(self) -> int:
        return self.s[-1]      

    def getMin(self) -> int:
        return self.sm[-1]
