class ListNode:

    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.dummy = ListNode(homepage)
        self.curr = self.dummy

    def visit(self, url: str) -> None:
        new_site = ListNode(url)
        self.curr.next = new_site
        new_site.prev = self.curr
        self.curr = new_site

    def back(self, steps: int) -> str:
        i = 1
        while i <= steps and self.curr.prev:
            self.curr = self.curr.prev
            i += 1
        return self.curr.val

    def forward(self, steps: int) -> str:
        i = 1
        while i <= steps and self.curr.next:
            self.curr = self.curr.next
            i += 1
        return self.curr.val


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)