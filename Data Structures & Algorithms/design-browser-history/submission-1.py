class ListNode:
    def __init__(self, val: str):
        self.next = None
        self.prev = None
        self.val = val

class BrowserHistory:
# ["BrowserHistory","visit","visit","visit","back","back","forward","visit","forward","back","back"]
# [["neetcode.com"],["google.com"],["facebook.com"],["youtube.com"],[1],[1],[1],["linkedin.com"],[2],[2],[7]]
    def __init__(self, homepage: str):
        # this pins down the homepage. Node 0
        self.dummy=ListNode(homepage)
        # this tracks the latest website visited
        self.tail=self.dummy
        # this tracks the size. initialize to 0 - denotes only homepage in history at start
        self.size=0
        # this tracks the curr. this is homepage at start
        self.curr = self.dummy

        # dummy-"neetcode"-tail-curr size=0
                

    def visit(self, url: str) -> None:
        # visit linkedin
        # nc ⇄ google ⇄ fb ⇄ yt        curr on fb, tail on yt, size 3
        new_site=ListNode(url)
        # new_site-"link"
        if self.size==0:
            self.dummy.next=new_site
            new_site.prev=self.dummy
        else:
            self.curr.next=new_site
            new_site.prev=self.curr
            # dummy-"neetcode"<=>"google"<=>"fb"-curr-tail<=>"yt" size=2
        self.tail=new_site # clear forward history
        self.curr=new_site
        self.size+=1
        # dummy-"neetcode"<=>"google"<=>"fb"<=>"yt"-tail-curr size=3

    def back(self, steps: int) -> str:
        i=0
        # dummy-"neetcode"<=>"google"<=>"fb"-curr<=>"yt"-tail size=3
        while(self.curr.prev and i<steps):
            self.curr=self.curr.prev
            i+=1
        return self.curr.val
        
    def forward(self, steps: int) -> str:
        i=0
        while(self.curr.next and i<steps):
            self.curr=self.curr.next
            i+=1
        return self.curr.val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)