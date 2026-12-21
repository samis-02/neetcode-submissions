from collections import deque

class MyStack:

    def __init__(self):
      self.q=deque()
      self.size=0

    def push(self, x: int) -> None:
        self.q.append(x)
        # 2,1,3
        self.size+=1
        # 3
        i=0
        while(i<self.size-1):
            # 2,1
            self.q.append(self.q.popleft())
            i+=1
        

    def pop(self) -> int:
        self.size-=1
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return not self.size


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()