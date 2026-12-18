class ListNode:
    def __init__(self, val):
        self.val=val
        self.next=None
        self.prev=None

class BrowserHistory:

    def __init__(self, homepage: str):
        self.curr=ListNode(homepage)
        # nc-curr

    def visit(self, url: str) -> None:
        new_site=ListNode(url)
        self.curr.next=new_site
        new_site.prev=self.curr
        self.curr=new_site
        # nc<=>goog<=>fb<=>yt-curr

    def back(self, steps: int) -> str:
        i=1
        while(self.curr.prev and i<=steps):
            self.curr=self.curr.prev
            i+=1
        return self.curr.val

    def forward(self, steps: int) -> str:
        i=1
        while(self.curr.next and i<=steps):
            self.curr=self.curr.next
            i+=1
        return self.curr.val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)