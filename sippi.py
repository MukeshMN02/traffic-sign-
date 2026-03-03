class node:
    def __init__ (self,val):
        self.data=val
        self.next=None
class linkedlist:
    def __init__ (self):
      self.head=None
      self.tail=None
def create(self,ele):
    nw=node(ele)
    if self.head is None:
        self.head=nw
        self.tail=nw
    else:
        self.tail.next=nw
        self.tail=nw
def printlist (self):
    temp=self.head
    while temp!=None:
        print(temp.data)
        temp=temp.next
obj=linkedlist()
ele=int(input())
while ele!=1:
    obj.create(ele)
    ele=int(input())
obj.printlist()        