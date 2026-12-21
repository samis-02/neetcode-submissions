class DynamicArray:
    
    def __init__(self, capacity: int):
        self.l=[None]*capacity
        self.cap=capacity
        self.size=0

    def get(self, i: int) -> int:
        return self.l[i]

    def set(self, i: int, n: int) -> None:
        self.l[i]=n

    def pushback(self, n: int) -> None:
        if self.size==self.cap:
            self.resize()
        self.l[self.size]=n
        self.size+=1

    def popback(self) -> int:
        val = self.l[self.size-1]
        self.size-=1
        return val

    def resize(self) -> None:
        # [1,2]
        # [0,0,0,0]
        new_arr=[None]*2*self.cap
        i=0
        while(i<self.size):
            new_arr[i]=self.l[i]
            i+=1
        self.l=new_arr
        self.cap*=2

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.cap
