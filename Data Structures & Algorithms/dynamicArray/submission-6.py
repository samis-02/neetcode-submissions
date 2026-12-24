class DynamicArray:
    
    def __init__(self, capacity: int):
        self.cap=capacity 
        self.arr=[None]*capacity
        self.size=0

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i]=n

    def pushback(self, n: int) -> None:
        if self.size==self.cap:
            self.resize()
        self.arr[self.size]=n
        self.size+=1

    def popback(self) -> int:
        val=self.arr[self.size-1]
        self.arr[self.size-1]=None
        self.size-=1
        return val

    def resize(self) -> None:
        new_arr=2*self.cap*[None]
        i=0
        while (i<self.size):
            new_arr[i]=self.arr[i]
            i+=1
        self.arr=new_arr
        self.cap*=2


    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.cap