class MinStack:

    def __init__(self):
        self.s = []
        self.m_stack = []

    def push(self, val: int) -> None:
        if not self.s:
            self.m_stack.append(val)
        else:
            self.m_stack.append(min(self.m_stack[-1], val))
        self.s.append(val)
        return

    def pop(self) -> None:
        if self.s:
            self.s.pop()
            self.m_stack.pop()
        return

    def top(self) -> int:
        return self.s[-1]

    def getMin(self) -> int:
        if self.m_stack:
            return self.m_stack[-1]

        
