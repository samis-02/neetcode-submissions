from collections import deque

class MyStack:

    def __init__(self):
        self.q_push=deque()
        self.q_pop=deque()

    def push(self, x: int) -> None:
        self.q_push.append(x)
        # [1,2]
        self.q_pop.append(x)
        # [1,2]
        i=0
        while i<len(self.q_pop)-1:
            self.q_pop.append(self.q_pop.popleft())
            i+=1
        # [2,1]
        return

    def pop(self) -> int:
        # [1,2]
        # [2,1]
        i=0
        # while i<len(self.q_push)-1:
        #     self.q_push.append(self.q_push.popleft())
        #     i+=1
        self.q_push.popleft()
        return self.q_pop.popleft()

    def top(self) -> int:
        return self.q_pop[0]

    def empty(self) -> bool:
        return not self.q_pop
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()