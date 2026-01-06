class Node:
    def __init__(self,data,next):
        self.data=data
        self.next=next

class LinkedList:
    def __init__(self):
        self.head=None

    def printList(self):
        if self.head==None:
            print("Blank")
        iter=self.head
        while(iter):
            print(iter.data,"-->",end="")   
            iter=iter.next

    def Insert_at_beginning(self,data):
        node = Node(data, self.head)
        self.head = node

    def Insert_at_End(self,data):
        iter=self.head
        while(iter.next):
            iter=iter.next
        iter.next=(Node(data,None)) 

    def construct(self,lst):
        head=self.head
        for ds in lst:
            self.Insert_at_End(ds)



ll=LinkedList()
ll.Insert_at_beginning(2)
ll.Insert_at_beginning(3)
ll.Insert_at_beginning(4)
ll.Insert_at_beginning(23)
ll.Insert_at_End(90)
ll.printList()
l2=LinkedList()
l2.construct(["apple","ball","cat"])
l2.printList()




