class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr=[None]*capacity
        self.capacity=capacity
        self.size=0

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i]=n

    def pushback(self, n: int) -> None:
        if self.size==self.capacity:
            self.resize()
        self.arr[self.size]=n
        self.size+=1   

    def popback(self) -> int:
        val = self.arr[self.size-1]
        self.arr[self.size-1]=None
        self.size-=1
        return val

    def resize(self) -> None:
        # [1,2,3] -
        # [1,2,3,None,None,None]
        new_arr = [None]*2*len(self.arr)
        i=0
        while(i<len(self.arr)):
            new_arr[i]=self.arr[i]
            i+=1
        self.arr=new_arr
        self.capacity*=2
        del new_arr

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity
